---
id: token-is-operator
type: gotcha
mistakes: [edge-cases]
evidence: [evaluate-reverse-polish-notation#16-19, evaluate-reverse-polish-notation#20]
tags: [python, strings, stack]
---
## Front
Evaluate RPN: Du erkennst Zahlen mit `t.isalnum()`. Welches Token aus `["10", "6", "9", "3", "+", "-11", "*"]` landet im falschen Zweig, und warum?

## Back
`"-11"`. `isalnum()` ist nur wahr, wenn **jedes** Zeichen ein Buchstabe oder eine Ziffer ist, und `-` ist keins. Die negative Zahl wird wie ein Operator behandelt: Sie holt zwei Werte vom Stack und legt nichts zurück. Beim nächsten `*` ist der Stack leer → `IndexError: pop from empty list`.

Robuster ist es, die vier Operatoren explizit zu prüfen und alles andere als Zahl zu nehmen:

```python
if t in {"+", "-", "*", "/"}:
    b, a = stack.pop(), stack.pop()
    ...
else:
    stack.append(int(t))
```

So bei dir am 20.11.: `isalnum()` in #16–19, ab #20 der Test auf die Operatoren.
