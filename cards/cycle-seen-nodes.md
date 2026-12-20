---
id: cycle-seen-nodes
type: bug
mistakes: [linked-list-nodes]
evidence: [linked-list-cycle-detection#0-1]
tags: [linked-list, hashset]
---
## Front
Linked List Cycle Detection: Die Liste `-2 → 2 → -2 → 2` hat **keinen** Zyklus. Was liefert dieser Code?

```python
current = head
seen = set()
while current.next != None:
    if current.val in seen:
        return True
    seen.add(current.val)
    current = current.next
return False
```

## Back
`True`. `seen` merkt sich **Werte**, aber Werte dürfen sich wiederholen. Beim zweiten Knoten mit `-2` sieht es aus wie ein Zyklus, obwohl es ein neuer Knoten ist.

Ein Zyklus heißt: derselbe **Knoten** kommt wieder. Also den Knoten selbst ins Set legen, Knoten sind hashbar über ihre Identität:

```python
seen = set()
while current:
    if current in seen:
        return True
    seen.add(current)
    current = current.next
return False
```

Ohne Extra-Speicher: Floyd mit `slow` (1 Schritt) und `fast` (2 Schritte), bei Zyklus gilt irgendwann `slow is fast`.

Bei dir am 19.12. (#0–1). #0 scheiterte vorher schon an der leeren Liste (`None.next`), #1 prüft `head == None`.
