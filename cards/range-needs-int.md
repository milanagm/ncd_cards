---
id: range-needs-int
type: gotcha
mistakes: [method-api]
evidence: [max-water-container#1, max-water-container#2, buy-and-sell-crypto#5, buy-and-sell-crypto#6, buy-and-sell-crypto#7, buy-and-sell-crypto#8, buy-and-sell-crypto#11, buy-and-sell-crypto#12, buy-and-sell-crypto#13, buy-and-sell-crypto#14, longest-substring-without-duplicates#25, longest-substring-without-duplicates#26, car-fleet#0, car-fleet#1, products-of-array-discluding-self#10, products-of-array-discluding-self#11, products-of-array-discluding-self#12, islands-and-treasure#0]
tags: [python, loops]
---
## Front
Was passiert bei `for i in range(prices):`, wenn `prices` eine Liste ist? Was war gemeint?

## Back
`TypeError: 'list' object cannot be interpreted as an integer`. `range` braucht eine **Zahl**, keine Liste.

Gemeint waren die Indizes: `range(len(prices))`. Brauchst du Index und Wert, dann `for i, p in enumerate(prices):`.

Bei dir: `range(heights)` bei Container With Most Water (#1, 24.10.) und `range(prices)` bei Buy and Sell (#5 am 6.11., #7 am 13.11., #11 und #13 am 16.11.). Dazwischen `range(enumerate(prices))` (#12): `enumerate` liefert Paare, auch das ist keine Zahl. #14 mit `range(len(prices))` ✔ Am 17.11. dann `range(s)` mit einem String (Longest Substring #25). Am 18.11. `range(position)` (Car Fleet #0). Am 20.11. zweimal hintereinander, `range(nums)` und `range(result)` (Products of Array #10–11).

Umgekehrt am 20.12. (Islands and Treasure #0): `row = len(grid)` und dann `for i in row:`. Über eine Zahl kann `for` nicht laufen → `TypeError: 'int' object is not iterable`. Auch hier fehlt `range`: `for i in range(row):`.
