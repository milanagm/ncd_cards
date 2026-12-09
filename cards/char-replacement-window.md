---
id: char-replacement-window
type: pattern
mistakes: [problem-model]
evidence: [longest-repeating-substring-with-replacement#6, longest-repeating-substring-with-replacement#7]
tags: [sliding-window]
---
## Front
Longest Repeating Character Replacement: Wann ist ein Fenster mit höchstens `k` Ersetzungen gültig? Und warum reicht es nicht, ab jedem `i` mit dem Zielzeichen `s[i]` zu zählen?

## Back
Gültig, wenn **Länge − Häufigkeit des häufigsten Zeichens ≤ k**. Ersetzt werden alle anderen Zeichen, nicht die am Anfang.

```python
count = {}
l = best = 0
for r, c in enumerate(s):
    count[c] = count.get(c, 0) + 1
    while (r - l + 1) - max(count.values()) > k:
        count[s[l]] -= 1
        l += 1
    best = max(best, r - l + 1)
return best
```

Mit festem Zielzeichen `s[i]` kann das erste Zeichen des Fensters nie ersetzt werden. Bei `"ABBB"`, k = 2, ist die beste Lösung „A durch B ersetzen“ → 4. Mit `s[i]` als Ziel kommt höchstens 3 heraus: ab `i = 0` werden die `B`s ersetzt, ab `i = 1` bleibt das `A` außen vor.

So bei dir #6 (26.10., dort noch hinter anderen Fehlern) und #7 (8.12.: 3 statt 4). Gelöst ist das Problem noch nicht.
