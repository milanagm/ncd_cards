---
id: loop-progress-rule
type: concept
mistakes: [loop-progress, pointer-movement]
evidence: [three-integer-sum#11, three-integer-sum#12-13, three-integer-sum#20, longest-consecutive-sequence#0, buy-and-sell-crypto#0-1, longest-repeating-substring-with-replacement#2, longest-substring-without-duplicates#10-11, binary-search#23-24, binary-search#25, binary-search#27, binary-search#28]
tags: [loops]
---
## Front
Woran erkennst du **vor** dem Abschicken, dass eine `while`-Schleife terminiert?

## Back
Jeder Pfad durch den Schleifenkörper muss die Abbruchbedingung **näher bringen**, z. B. den Abstand `r - l` verkleinern. Prüfe jeden Zweig einzeln:

- Zweig ohne Update? → Endlosschleife (3Sum: nach einem Treffer kein `l += 1` / `r -= 1`)
- Update in die falsche Richtung? → Endlosschleife (`p_r += 1`)
- `continue` vor dem Update? → Endlosschleife (`if v > 0: continue`)
- Bedingung hängt gar nicht von den Daten ab? → `while (i+1) - i == 1` ist immer wahr
- Wert statt Pointer geändert? → `prices[p_l] -= 1` lässt `p_l` stehen (Buy and Sell)
- Update nur in einer inneren Schleife? → läuft die nicht, hängt die äußere (`while p < len(s)`, Longest Substring)
- Schritt kann 0 werden? → `(r - l) // 2` ist 0, sobald nur noch 1–2 Elemente übrig sind. Binary Search #23–25 und #27–28: `pointer = pointer + step_size` bleibt dann stehen. Rechne den Pointer aus den Grenzen neu (`l + (r - l) // 2`), dann bewegen sich `l` oder `r` in jeder Runde.

Alle 15 deiner Timeouts waren genau das: 10 bis zum 27.10., dann 5 bei Binary Search am 18.12.
