---
id: slice-window-bound
type: gotcha
mistakes: [off-by-one]
evidence: [permutation-string#5-6, permutation-string#7, permutation-string#8-9, permutation-string#11]
tags: [python, slicing, sliding-window]
---
## Front
Fenster fester Länge `w` über `s2`, gelesen als `s2[l:r]`, mit `l = 0` und `r = w` am Start. Heißt die Bedingung `while r < len(s2)` oder `while r <= len(s2)`?

## Back
`while r <= len(s2)`. Das Slice-Ende `r` ist **exklusiv**: Das letzte Fenster ist `s2[len(s2) - w : len(s2)]`, also mit `r == len(s2)`. Mit `<` wird es nie geprüft. Bei `s1 = "a"`, `s2 = "a"` gibt es nur dieses eine Fenster, und das Ergebnis ist False statt True.

Einfacher zu lesen: über die Startpositionen laufen, `for l in range(len(s2) - w + 1):`, und `s2[l:l + w]` vergleichen.

So bei dir am 9.12. (Permutation in String #5–6), #7 mit `<=` ✔

Am 18.12. derselbe Fehler noch einmal: `r = len(s1)` mit `while r < len(s2)` → `('a', 'a')` liefert False (#8–9). #11 lässt `r` auf dem letzten Zeichen des Fensters stehen (`r = len(s1) - 1`) und liest `s2[l:r+1]` ✔
