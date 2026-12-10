---
id: window-contiguous
type: concept
mistakes: [problem-model]
evidence: [permutation-string#0, permutation-string#4, permutation-string#7]
tags: [sliding-window, strings]
---
## Front
Permutation in String, `s1 = "ab"`, `s2 = "eidboaoo"`. Du sammelst alle Zeichen aus `s2`, die in `s1` vorkommen, und vergleichst sie sortiert mit `s1`. Was kommt heraus, und warum ist das falsch?

## Back
`True`, denn gesammelt wird `b`, dann `a`. Die beiden stehen aber nicht nebeneinander, dazwischen liegt ein `o`. Gesucht ist ein **zusammenhängender** Teilstring.

Ein Zeichen, das nicht in `s1` vorkommt, darf nicht übersprungen werden: Es macht jedes Fenster ungültig, das es enthält.

Robust: ein Fenster **fester Länge** `len(s1)` über `s2` schieben und die Zählungen vergleichen.

```python
n = len(s1)
need = Counter(s1)
window = Counter(s2[:n])
if window == need:
    return True
for r in range(n, len(s2)):
    window[s2[r]] += 1
    window[s2[r - n]] -= 1
    if window == need:
        return True
return False
```

Bei dir #0 und #4 (8.–9.12.), beide Male `True` für `eidboaoo`. Gelöst am 9.12. mit einem Fenster fester Länge und sortiertem Vergleich (#7).
