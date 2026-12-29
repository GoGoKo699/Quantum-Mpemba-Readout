# Resolving a tilt against a population change

[Model and theorem](README.md) · [Adaptive groups](blocks.md) · [Numerical enclosures](../verification/README.md)

Write $`z=a e^{-t}`$ for the transverse component, so the competing longitudinal change has magnitude $`ksz`$. We use squared fidelity $`F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1^2`$. The [standard fidelity inequalities](../learning/bridge.md) imply

```math
D(\rho^{\otimes n},\sigma^{\otimes n})\le\sqrt{1-F(\rho,\sigma)^n}.
```

Here and below $`D`$ denotes trace distance (half the trace norm of the difference). We ultimately need upper and lower bounds on the tilted signal that are separated by less than the change in order.

## Energy counts

Set $`p=(1-r)/2`$ and $`w=p+ksz/2`$. The diagonal alternative B commutes with equilibrium. Measuring energy independently and counting minority outcomes is optimal for every cap since this basis retains the entire state. With $`F_{n,p}`$ the binomial CDF, the exact score is

```math
\begin{aligned}
j_* &=\left\lfloor
\frac{n\log[(1-p)/(1-w)]}{\log[w(1-p)/(p(1-w))]}
\right\rfloor,\\
D_B&=F_{n,p}(j_*)-F_{n,w}(j_*).
\end{aligned}
```

Indeed the likelihood ratio grows geometrically with the count and crosses one there. For $`z=v/\sqrt n`$, the means differ by $`kv`$ in null standard deviations since $`p(1-p)=s^2/4`$. Expanding both logarithms through the quadratic term gives $`j_*=np+n(w-p)/2+O(1)`$. Both standardized counts have normal limits by the bounded triangular-array central limit theorem, with asymptotically equal standard deviations. Thus $`D_B\to G(kv)`$. This also holds along sequences tending to any fixed positive $`v`$.

## Before relaxation

The [quantum Chernoff trace inequality](../references/README.md) at exponent one half gives $`D_A(n,0)\ge 1-C_A^n`$, where $`C_A=\mathrm{Tr}(\sqrt\tau\sqrt A)`$. Compare this with $`D_B(n,0)\le1-F_B^n/2`$, where $`F_B=F(\tau,B)`$. At $`z=a`$,

```math
\begin{aligned}
u &= (1+s)(1+\sqrt{s^2-a^2}),\\
C_A &= (u+r^2)/(2\sqrt u),\\
F_B &= \left(\sqrt{pw}+\sqrt{(1-p)(1-w)}\right)^2.
\end{aligned}
```

To obtain the middle line, use $`\sqrt\rho=(\rho+\sqrt{\det\rho}\,I)/\sqrt{1+2\sqrt{\det\rho}}`$ for a qubit. The two negative logarithms are respectively about 0.0004640103 and 0.0003261203. The [enclosure check](../verification/check.py) gives $`5027\log(F_B/C_A)>\log2`$. Hence A is farther initially for every $`n\ge5027`$. At large size that initial gap becomes small as both scores approach one. We need a second, finite-contrast certificate.

## Upper bound for the tilt

The identity $`F(\rho,\sigma)=\mathrm{Tr}(\rho\sigma)+2\sqrt{\det\rho\,\det\sigma}`$ follows by squaring the sum of the two singular values of $`\sqrt\rho\sqrt\sigma`$. For the tilt it gives

```math
\begin{aligned}
f &= 1-\frac{s z^2}{2(s+\sqrt{s^2-z^2})},\\
D_A &\le \sqrt{1-f^n},\\
\limsup_{n\to\infty} D_A(n,t_n(v))
&\le U(v)=\sqrt{1-e^{-v^2/4}}.
\end{aligned}
```

The last step uses fixed $`s>0`$. This rules out A remaining farther at sufficiently small positive $`v`$, since $`U'(0+)=1/2`$ and $`k/\sqrt{2\pi}>1/2`$.

## A joint measurement with a lower guarantee

Resolve total spin $`j`$. For a qubit with Bloch length $`R`$ and unit direction $`u_0`$, the product state is proportional to $`\exp(2\,\mathrm{arctanh}(R)\,J_{u_0})`$, where $`J_{u_0}`$ is half the sum of the Pauli components along the axis. Addition of angular momenta splits this operator into spin sectors, with the identity on each multiplicity space. The weights over $`j`$ can differ between the states. Within one sector, magnetic number $`j-\ell`$ has probability proportional to

```math
\left(\frac{1-R}{1+R}\right)^\ell,
\qquad \ell=0,\ldots,2j .
```

For the null $`R=r`$, and for the tilt $`R=\sqrt{r^2+z^2}`$. The probability of any excitation is at most $`q=(1-r)/(1+r)`$, by summing the truncated geometric series. In each state replace the sector by its own highest-weight projector, retaining its sector probability and normalized multiplicity identity. The cost is at most $`q`$ in trace distance per state, because the replacement removes exactly the excited probability.

The two axes make angle $`\theta=\arctan(z/r)`$. A highest-weight state is the symmetric product of $`2j`$ aligned spins. Its squared overlap with the rotated one is $`o^{2j}`$, with

```math
o=\cos^2(\theta/2)=\frac{1+r/\sqrt{r^2+z^2}}{2}.
```

The factor $`o`$ already includes the square. For sector probabilities $`u_j,w_j`$ and respective projectors $`P_j,Q_j`$, diagonalizing in their span gives

```math
\begin{aligned}
\tfrac12\|u_jP_j-w_jQ_j\|_1
&=\tfrac12\sqrt{(u_j+w_j)^2-4u_jw_j o^{2j}}\\
&\ge \tfrac12(u_j+w_j)\sqrt{1-o^{2j}}.
\end{aligned}
```

This is an operational lower bound. Discard the multiplicity label and measure the positive and complementary spectral subspaces of the weighted difference in each sector. The weights follow from the known states by taking the traces against the sector projectors. For these fixed measurements the success bias on the real states differs by at most $`2q`$ from the value on the replacements, by the variational definition of trace distance.

For $`0\lt\delta\lt r/2`$, each state assigns probability at most $`e^{-2n\delta^2}`$ to $`j\lt n(r/2-\delta)`$. Indeed $`j`$ dominates the measured magnetic number along the state's own axis, and the latter is a sum of independent spins of mean at least $`r/2`$ with outcome range one. Apply Hoeffding's inequality. This is a bound on sector weights and needs no axis information from the unknown hypothesis in the detector.

Summing the sector inequalities yields

```math
D_A\ge (1-e^{-2n\delta^2})\sqrt{1-o^{n(r-2\delta)}}-2q.
```

At fixed $`v`$, $`o=1-v^2/(4nr^2)+O(n^{-2})`$. Take $`n\to\infty`$ first and then $`\delta\downarrow0`$ to obtain

```math
\liminf_{n\to\infty}D_A(n,t_n(v))
\ge L(v)=\sqrt{1-e^{-v^2/(4r)}}-2q .
```

## Crossing certificates

The following outward bounds can be checked using the [interval calculation](../verification/README.md).

| Remaining signal | Joint score of A | Limiting score of B |
|---|---|---|
| 3 | Lower limit above 0.94495 | Below 0.94264 |
| 1/2 | Upper limit below 0.24615 | Above 0.24856 |

These are strict inequalities and persist for small variations of the preparation parameters and polarization in this family. The spin bound by itself needs a sufficiently polarized bath. We do not use a zero-temperature approximation. At $`n=10^6`$ and $`\delta=1/500`$, the finite formulas give A above 0.94413 and B below 0.93220 at the earlier time. At the later time A is below 0.24615 and B above 0.24685. Both tests see the same time evolution throughout.

[What changes when measurements must stop after each group?](blocks.md)
