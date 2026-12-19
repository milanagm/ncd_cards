---
id: sliding-window-shrink
type: trace
mistakes: [window-shrink]
evidence: [longest-substring-without-duplicates#0-1, longest-substring-without-duplicates#2-4, longest-substring-without-duplicates#18, longest-substring-without-duplicates#19, longest-substring-without-duplicates#20, longest-substring-without-duplicates#21, longest-substring-without-duplicates#27, longest-substring-without-duplicates#28, longest-substring-without-duplicates#29-30, longest-substring-without-duplicates#31, longest-substring-without-duplicates#34, longest-substring-without-duplicates#35, longest-substring-without-duplicates#36, longest-substring-without-duplicates#38, longest-substring-without-duplicates#40, longest-substring-without-duplicates#41-42, longest-substring-without-duplicates#43]
tags: [sliding-window, strings]
---
## Front
Longest Substring Without Repeating Characters, `s = "dvdf"`. Das Fenster ist `"dv"`, jetzt kommt bei `r = 2` das zweite `d`. Wohin springt `l`, und was passiert mit Set und Länge?

```viz
kind: array
values: [d, v, d, f]
pointers: {l: 0, r: 2}
highlight: [0, 1]
caption: "Fenster \"dv\", s[2] = d ist schon drin"
```

## Back
`l` rückt nur so weit, bis das alte `d` draußen ist, also auf 1. Das `v` bleibt im Fenster.

```viz
kind: array
values: [d, v, d, f]
pointers: {l: 1, r: 2}
highlight: [1, 2]
caption: "Fenster \"vd\", danach \"vdf\" mit Länge 3"
```

```python
while s[r] in seen:
    seen.remove(s[l])
    l += 1
seen.add(s[r])
best = max(best, r - l + 1)
```

Drei Schritte, in dieser Reihenfolge: schrumpfen, **dann** das neue Zeichen aufnehmen, Länge aus den Pointern berechnen. Deine Zwischenstände am 27.10.: neues Zeichen nicht ins Set (#18), `seen.add(v)` in der while-Schleife → KeyError (#19), Länge nicht neu berechnet (#20). Am Vortag hattest du beim Duplikat nur das neue Zeichen behalten (`sub = [i]`, #2–4). Damit geht bei `"dvdf"` das `v` verloren, #4 lieferte 2 statt 3.

Am 17.11. dieselben Zwischenschritte noch einmal: erst weder Set noch Länge nachgezogen (#27: 4 statt 3), dann das Zeichen ins Set, aber die Länge nicht verkleinert (#28), dann verkleinert, aber das neue Zeichen nicht mitgezählt (#29–30: 2 statt 3). #31 ✔

Am 8.12. mit Liste plus Set: erst nur aus der Liste entfernt, nicht aus dem Set (#34, IndexError), dann aus dem Set entfernt, aber das neue Zeichen nicht wieder eingetragen (#35: 4 statt 3). #36 ✔ Liste und Set müssen immer dieselben Zeichen enthalten.

Am 10.12. mit zwei Pointern noch einmal dasselbe Muster: `l` rückte vor, die übersprungenen Zeichen blieben aber in `seen` → `tmmzuxt` lieferte 4 statt 5 (#38). #40 entfernt sie beim Vorrücken ✔

Am 18.12. wieder mit Liste plus Set: das alte Zeichen raus aus Liste und Set, das neue aber nicht hinein → `dvdf` liefert 2 statt 3 (#41–42, wie #35). Dann aus dem Set entfernt, aber in der Liste gelassen → das Fenster enthält Duplikate, `xxxx` liefert 2 statt 1 (#43). Noch offen.
