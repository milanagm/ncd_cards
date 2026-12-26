"""Judge one submission in a child process: test spec as JSON on stdin, one JSON verdict line on stdout.

Run as a script with `python -I`, never imported, so the submission cannot shadow pipeline modules.
Statuses: PASS | WRONG_ANSWER | RUNTIME_ERROR | TIMEOUT | LOAD_ERROR. Like a judge, it stops at the
first failing case.
"""
import copy
import json
import resource
import signal
import sys
import traceback

# What NeetCode's Python runner has in scope without imports.
PREAMBLE = ("from typing import *\nfrom collections import *\n"
            "import collections, heapq, math, itertools, functools, bisect\n"
            "class ListNode:\n"
            "    def __init__(self, val=0, next=None):\n"
            "        self.val = val\n"
            "        self.next = next\n"
            "class TreeNode:\n"
            "    def __init__(self, val=0, left=None, right=None):\n"
            "        self.val = val\n"
            "        self.left = left\n"
            "        self.right = right\n")
TIME_LIMIT_S = 2.0
MEMORY_LIMIT = 1 << 30
MAX_NODES = 100_000  # longer than any test list: the returned list has a cycle


class Timeout(Exception):
    pass


def on_alarm(signum, frame):
    raise Timeout()


def location(exc, path):
    """Line of the submission where the exception surfaced."""
    frames = [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == path]
    if not frames:
        return {}
    return {"line": frames[-1].lineno, "code": (frames[-1].line or "").strip()}


def short(value, limit=160):
    text = repr(value)
    return text if len(text) <= limit else text[:limit] + "…"


def to_nodes(node_class, values):
    head = None
    for v in reversed(values):
        head = node_class(v, head)
    return head


def to_cycle(node_class, values, pos):
    """List whose tail points back to the node at index pos (-1: no cycle)."""
    nodes = [node_class(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


def to_tree(node_class, level_order):
    """Binary tree from LeetCode's level order with None for missing children."""
    if not level_order:
        return None
    root = node_class(level_order[0])
    queue, i = [root], 1
    for node in queue:
        for side in ("left", "right"):
            if i < len(level_order) and level_order[i] is not None:
                child = node_class(level_order[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def from_tree(root):
    """Binary tree back to level order with None gaps, trailing None cut; raises ValueError for non-trees."""
    out, queue, seen = [], [root], 0
    for node in queue:
        if node is None:
            out.append(None)
            continue
        if not hasattr(node, "val") or not hasattr(node, "left") or not hasattr(node, "right"):
            raise ValueError(f"returns {type(node).__name__} instead of TreeNode")
        seen += 1
        if seen > MAX_NODES:
            raise ValueError("returned tree has a cycle")
        out.append(node.val)
        queue += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val == val:
            return node
        stack += [node.left, node.right]
    raise ValueError(f"no node with value {val}")


def from_nodes(head):
    """Linked list back to a Python list; raises ValueError for anything that is not a node chain."""
    values = []
    while head is not None:
        if not hasattr(head, "val") or not hasattr(head, "next"):
            raise ValueError(f"returns {type(head).__name__} instead of ListNode")
        if len(values) >= MAX_NODES:
            raise ValueError("returned list has a cycle")
        values.append(head.val)
        head = head.next
    return values


def run_ops(cls, ops, params, expected):
    """Design problems: ops[0] constructs the object, every later op is a method call. Results of calls
    whose expected output is None (push, pop, ...) are not compared."""
    obj = cls(*params[0])
    results = [None]
    for op, p, e in zip(ops[1:], params[1:], expected[1:]):
        result = getattr(obj, op)(*p)
        results.append(None if e is None else result)
    return results


def normalize(compare, value):
    if compare == "groups":
        return sorted(sorted(group) for group in value)
    if compare == "unordered":
        return sorted(value)
    return value


def run(path, spec):
    namespace = {"__name__": "submission"}
    try:
        exec(PREAMBLE, namespace)
        exec(compile(open(path, encoding="utf-8").read(), path, "exec"), namespace)
        solution = namespace[spec.get("class", "Solution")]
    except BaseException as e:
        return {"status": "LOAD_ERROR", "error": f"{type(e).__name__}: {e}", **location(e, path)}

    compare, cases = spec["compare"], spec["cases"]
    for i, case in enumerate(cases):
        failed = {"passed": i, "total": len(cases), "input": short(case["args"])}
        args = copy.deepcopy(case["args"])
        if compare in ("linked_list", "inplace_list"):
            for k in spec.get("list_args", [0]):
                args[k] = to_nodes(namespace["ListNode"], args[k])
        elif compare == "cycle":
            args = [to_cycle(namespace["ListNode"], *args)]
        elif compare in ("tree", "tree_in"):
            args[0] = to_tree(namespace["TreeNode"], args[0])
        elif compare == "tree_node":
            root = to_tree(namespace["TreeNode"], args[0])
            args = [root] + [find_node(root, v) for v in args[1:]]
        head = args[0] if args else None
        signal.setitimer(signal.ITIMER_REAL, TIME_LIMIT_S)
        try:
            if compare == "design":
                got = run_ops(solution, *args, case["expected"])
            elif compare == "codec":
                instance = solution()
                got = instance.decode(instance.encode(args[0]))
            else:
                instance = solution()
                got = getattr(instance, spec["method"])(*args)
        except Timeout:
            return {"status": "TIMEOUT", **failed}
        except MemoryError:
            return {"status": "TIMEOUT", **failed, "note": "MemoryError: the loop keeps growing a container"}
        except BaseException as e:
            return {"status": "RUNTIME_ERROR", **failed, "error": f"{type(e).__name__}: {e}", **location(e, path)}
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)

        expected = case["expected"]
        if compare == "inplace":
            got = head
        if compare == "tree":
            try:
                got = from_tree(got)
            except ValueError as e:
                return {"status": "WRONG_ANSWER", **failed, "expected": short(expected), "got": short(got),
                        "note": str(e)}
        if compare == "tree_node":
            if not hasattr(got, "val"):
                return {"status": "WRONG_ANSWER", **failed, "expected": short(expected), "got": short(got),
                        "note": f"returns {type(got).__name__} instead of TreeNode"}
            got = got.val
        if compare in ("linked_list", "inplace_list"):
            try:
                got = from_nodes(head if compare == "inplace_list" else got)
            except ValueError as e:
                return {"status": "WRONG_ANSWER", **failed, "expected": short(expected), "got": short(got),
                        "note": str(e)}
        if got is not None and not isinstance(got, (list, bool, int)):
            return {"status": "WRONG_ANSWER", **failed, "expected": short(expected), "got": short(got),
                    "note": f"returns {type(got).__name__} instead of {type(expected).__name__}"}
        try:
            ok = got is not None and normalize(compare, got) == normalize(compare, expected)
        except TypeError:
            ok = False
        if not ok:
            return {"status": "WRONG_ANSWER", **failed, "expected": short(expected), "got": short(got)}
    return {"status": "PASS", "passed": len(cases), "total": len(cases)}


def main():
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT, MEMORY_LIMIT))
    signal.signal(signal.SIGALRM, on_alarm)
    verdict = run(sys.argv[1], json.loads(sys.stdin.read()))
    sys.stdout.write("\n" + json.dumps(verdict) + "\n")


if __name__ == "__main__":
    main()
