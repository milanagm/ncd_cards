---
id: min-max-clamp
type: gotcha
mistakes: [min-max-clamp]
evidence: [binary-search#14-16, binary-search#28]
tags: [python, builtins, binary-search]
---
## Front
`p` soll nach dem Sprung **höchstens** der letzte Index sein. Welche Zeile ist richtig?

```python
p = max(p + step, len(nums) - 1)
p = min(p + step, len(nums) - 1)
```

## Back
`min`. `min(x, obergrenze)` deckelt nach oben: Der kleinere Wert gewinnt, also nie mehr als `len(nums) - 1`. Mit `max` wird `p` **mindestens** der letzte Index, oft mehr → IndexError.

Merksatz: Obergrenze → `min`, Untergrenze → `max`. Beides zusammen: `max(0, min(x, len(nums) - 1))`.

Bei dir am 18.12. zweimal vertauscht:

- Binary Search #14–16: `max(p + (p + 1)// 2, len(nums) -1)` und `min((p) // 2, 0)`. IndexError in #14–15, #17 tauscht beide.
- #28: `step_size = min(1, (r - l) // 2)` sollte den Schritt auf **mindestens** 1 bringen. `min` lässt ihn bei 0, `pointer` bleibt stehen → TIMEOUT. #29 mit `max(1, …)` ✔
