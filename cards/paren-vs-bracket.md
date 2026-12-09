---
id: paren-vs-bracket
type: gotcha
mistakes: [call-vs-subscript]
evidence: [two-integer-sum#10-14, two-integer-sum#21, longest-consecutive-sequence#31, longest-consecutive-sequence#32, longest-consecutive-sequence#33]
tags: [python]
---
## Front
`a = [3, 4]`. Was passiert bei `a(-1)`, und was bei `sorted[a]`? Wann nimmst du `()`, wann `[]`?

## Back
- `a(-1)` → `TypeError: 'list' object is not callable`. Eine Liste ist keine Funktion. Das letzte Element ist `a[-1]`.
- `sorted[a]` → `TypeError: 'builtin_function_or_method' object is not subscriptable`. Eine Funktion wird aufgerufen: `sorted(a)`.

Faustregel: `()` **ruft auf** (Funktion, Methode, Klasse), `[]` **greift zu** (Index, Key, Slice) oder parametrisiert Typen (`List[int]`).

Bei dir: `nums: List(int)` und `sorted[i, cmplmentIndx]` (Two Sum, Oktober), am 8.12. `a(-1)` zweimal hintereinander (Longest Consecutive #31–32).
