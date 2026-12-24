from __future__ import annotations

import math
def solve(a,b,m):
    if m<=0: raise ValueError("modulus must be positive")
    g=math.gcd(a,m)
    if b%g: return []
    mm=m//g; x=(pow(a//g,-1,mm)*(b//g))%mm if mm>1 else 0
    return [(x+k*mm)%m for k in range(g)]
