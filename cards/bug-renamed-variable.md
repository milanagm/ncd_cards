---
id: bug-renamed-variable
type: bug
mistakes: [wrong-variable]
evidence: [binary-search#0-1, reverse-a-linked-list#3, reverse-a-linked-list#13, reverse-a-linked-list#14, minimum-stack#4, daily-temperatures#1, top-k-elements-in-list#21, top-k-elements-in-list#25-26, top-k-elements-in-list#44-45, binary-tree-diameter#0, balanced-binary-tree#0]
tags: [python, naming]
---
## Front
Wo crasht das, und mit welchem Fehler?

```python
prev, current = None, head

while curr != None:
    temp = current.next
    current.next = prev
    prev = current
    current = temp

return prev
```

## Back
Gleich in der Bedingung: `NameError: name 'curr' is not defined`. Die Variable heißt `current`.

Regel: Nach dem Umbenennen oder Abtippen einer Lösung jeden Namen einmal gegen seine Definition lesen.

Der gleiche Crash bei dir: `return i`, während der Index noch `mitte` hieß (Binary Search #0–1), und `while p > 0` statt `p_next` (Reverse Linked List #3). Am 1.11. noch zweimal: `min(stack)` statt `self.stack` (Min Stack #4) und `v2`, das es nie gab (Daily Temperatures #1). Am 9.11. `count` statt `counts` in einer Zeile, die du aus einer älteren Lösung übernommen hast (Top K #21). Einen Tag später zweimal `counts.get(n, ...)`, obwohl die Schleifenvariable inzwischen `i` hieß (Top K #25–26). Am 8.12. `return result`, die Liste hieß `results` (Top K #45).

Am 26.12. zweimal bei Bäumen: `max_path = max(max_path, ...)`, angelegt war aber `max_depth` (Diameter #0, hier als `UnboundLocalError`, weil die Zuweisung `max_path` lokal macht). Ohne Crash, aber genauso: `diff` sauber berechnet und dann `return depth(root) <= 1` statt `diff <= 1` (Balanced Binary Tree #0).
