"""The test enumerates every replacement mask through ten inputs and checks the squared segment-length identity and the separation of the limiting scores at a conservative finite coefficient."""
from itertools import product
from math import sqrt, erf

p = .31
for n in range(2,11):
    observed = 0.
    for mask in product((0,1),repeat=n-1):
        ends = [0]+[i+1 for i,b in enumerate(mask) if b]+[n]
        u = sum((i-j)**2 for i,j in zip(ends,ends[1:]))/n**2
        observed += u*p**sum(mask)*(1-p)**(n-1-sum(mask))
    theory = (n+2*sum((n-j)*(1-p)**j for j in range(1,n)))/n**2
    assert abs(observed-theory) < 1e-10
upper = erf(sqrt(10/8))+1e4*4503**1.5*sqrt(2e-32)
assert upper < .89 and erf(3*1.267/sqrt(8)) > .94
print(upper)
print("OK")
