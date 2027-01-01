"""Can a midpoint decision preserve the thermal reversal?"""
from math import sqrt, exp, atanh, hypot

r, c = .999, .004
H = exp(-9/16)
S = sqrt(1-H*H)
E = 8*c*r/9*(atanh(S)/S-1)
X, Z = r*S, r*H
bound = hypot(X, (X-E)*Z)-E
assert E < .001472 and bound > .94276
print("Limiting lower bound", bound)
n = 100000
z = 3/sqrt(n)
w = hypot(r,z/2)
q = r*z/(2*w)
lam = sqrt(1-q*q)
x, h, H, S = 0., w/lam, 1., 0.
for j in range(1,n+1):
    H1 = lam*H
    S1 = sqrt(1-H1*H1)
    su, sd, cu, cd = q*H/S1, q/S1, S/S1, lam*S/S1
    x, h = x*cu+q*h*su, (h*cu-q*x*su)*cd+w*su*sd
    H, S = H1, S1
    if j == n//2:
        print("Half-run symmetric test", x, "two halves", hypot(x, h*x))
        assert x < .83 and hypot(x,h*x) > .943
    if j < n:
        x *= 1-c/n
        h *= 1-c/n
assert x < .9422
print("Uninterrupted recurrence", x)
print("OK")
