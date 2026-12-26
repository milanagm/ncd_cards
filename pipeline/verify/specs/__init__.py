"""One module per NeetCode problem: METHOD, COMPARE, reference(), CASES and random_case(rng).

COMPARE is one of: exact | unordered (list order irrelevant) | groups (order of groups and inside
groups irrelevant) | codec (decode(encode(x)) must equal x) | linked_list (the arguments at LIST_ARGS, by default
only the first, are passed as ListNode chains, the returned chain is compared as a list; write inputs and reference with plain lists) |
inplace (the return value is ignored, the first argument is compared after the call) |
inplace_list (like linked_list, but the return value is ignored and the list
starting at the original head is compared after the call) |
cycle (args are (values, pos): a list whose tail points to index pos, -1 for none) |
tree (the first argument is a tree in LeetCode's level order with None for gaps, the returned tree is
compared in the same form) |
tree_in (the first argument is a tree as for tree, the result is compared exactly) |
tree_node (args are (level_order, *values): the tree in LeetCode's level order with None for gaps, every
further value is passed as the node holding it; the returned node is compared by its val) |
design (CLASS names the class; args are (ops, params) as on LeetCode, the first op constructs the object,
reference returns one output per op with None where nothing is compared).
Fixed CASES and random cases must stay within the problem's constraints, otherwise correct
submissions get flagged.
"""
import importlib
import inspect


def module_name(slug):
    return f"{__name__}.{slug.replace('-', '_')}"


def load(slug):
    """Return the spec module for a problem slug, or None if nobody has written one yet."""
    name = module_name(slug)
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name == name:
            return None
        raise


def fingerprint(spec):
    """Changes whenever the spec source changes, so verdicts made with an older spec get re-run."""
    import hashlib
    return hashlib.sha1(inspect.getsource(spec).encode()).hexdigest()[:12]
