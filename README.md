# linear-congruence

Solve the linear congruence `a x ≡ b (mod m)` and return every solution residue.

## Python API

```python
from linear_congruence import solve
solutions = solve(a, b, m)
```

The result is a list of residues in `[0, m)`. If no solution exists, the list is empty. A solution exists exactly when `gcd(a, m)` divides `b`.

```python
from linear_congruence import solve
print(solve(4, 2, 6))  # [2, 5]
```

The modulus `m` must be positive.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
