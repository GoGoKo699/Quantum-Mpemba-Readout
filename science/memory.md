# One qubit carries the reversal

[Two tests](README.md) · [Energy counts and fidelity](joint.md) · [Classical-record limit](blocks.md) · [Receiver derivation](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/88af17404b96f02c1b0d79f72ff7ad92645c6fae/science/parity.md)

Allow one fresh input at a time, one **noiseless qubit** between arrivals and free classical memory. Consume each specimen. Fresh workspace is allowed within an arrival. There is no other coherent connection or prior entanglement across arrivals. Write $`D_P^{\mathrm{mem}}`$ for the supremum of twice the success probability minus one in this model. As in the [original experiment](README.md#two-separate-binary-tests), optimize each known preparation against equilibrium separately.

**Theorem.** At $`v=3`$ the lower limit of the optimized tilt score minus the population score exceeds 0.00225. At $`v=1/2`$ the lower limit of the reverse difference also exceeds 0.00225. These conclusions hold with the original $`r=0.999`$, $`a=1/25`$, $`k=1.267`$ and $`t_n(v)=\log(a\sqrt n/v)`$. The construction works even with uniformly vanishing interaction angles. In this streaming model the minimum persistent quantum dimension for the two optimized orderings with fixed margins is **two**.

## Center the actual pair

Put $`z=v/\sqrt n`$. Before each interaction rotate by $`-\theta`$ about the $`y`$ axis, with $`\tan\theta=z/(2r)`$. The rotation takes the midpoint of the two Bloch vectors to the positive longitudinal axis. Write

```math
w=\sqrt{r^2+z^2/4},\qquad q=\frac{rz}{2w}.
```

Since $`x'=x\cos\theta-r\sin\theta`$ and $`h'=r\cos\theta+x\sin\theta`$ for the incoming states, their new coordinates are

| Hypothesis | Transverse | Longitudinal |
|---|---:|---:|
| Equilibrium | $`-q`$ | $`w-z^2/(4w)`$ |
| Tilt | $`+q`$ | $`w+z^2/(4w)`$ |

The longitudinal difference survives. Replacing both entries by their average in the product states would require a separate argument. We take an average only after deriving the detector update.

## Two angles per arrival

Use the [two-plane exchange](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/88af17404b96f02c1b0d79f72ff7ad92645c6fae/science/parity.md#attaining-both-equalities) with local notation

```math
\lambda=\sqrt{1-q^2},\quad R=w/\lambda,\quad
H_j=\lambda^j,\quad S_j=\sqrt{1-H_j^2}.
```

Each longitudinal entry has magnitude at most $`\lambda`$, so the memory can start at $`(0,0,R)`$. For example, prepare a diagonal mixture with ground probability $`(1+R)/2`$. For setting $`j`$, choose $`U_j,D_j\in[0,\pi/2]`$ with

```math
\sin U_j=qH_{j-1}/S_j,\qquad \sin D_j=q/S_j .
```

With memory first, rotate the ordered odd pair $`(|01\rangle,|10\rangle)`$ by $`(U_j+D_j)/2`$ and the even pair $`(|00\rangle,|11\rangle)`$ by $`(U_j-D_j)/2`$. Positive angles take the first vector toward the second. The receiver may change excitation number and uses the known phase frame. Discard the arrival. After all inputs measure $`X`$ on the memory, deciding tilt on the positive outcome. All controls are fixed in advance.

Let $`x`$ be half the difference of the two memory transverse components (tilt minus null) and $`h`$ the mean of their longitudinal components. The measurement bias is exactly $`x`$. The partial trace in the [gate calculation](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/88af17404b96f02c1b0d79f72ff7ad92645c6fae/science/parity.md#the-measured-coordinates) gives

```math
\begin{aligned}
x'&=x\cos U+qh\sin U,\\
h'&=(h\cos U-qx\sin U)\cos D\\
&\quad+w\sin U\sin D .
\end{aligned}
```

The opposite transverse signs turn a difference into a sum in the first row and a sum into a difference in the second. The longitudinal input enters additively, so its two offsets cancel exactly. No sign is revealed to the apparatus.

With settings $`1,\ldots,n`$, these coordinates go from $`R(0,1)`$ to $`R(S_j,H_j)`$ after step $`j`$. Indeed $`\cos U_j=S_{j-1}/S_j`$ and $`\cos D_j=\lambda S_{j-1}/S_j`$. Substitution in the first row gives $`RS_j`$, and the second gives $`R\lambda H_{j-1}`$. Thus the **achieved** score is

```math
B_n(v)=R\sqrt{1-(1-q^2)^n}.
```

At a million copies, $`B_n(3)>0.94488`$ while the population score is below 0.93220. The late [joint bound](joint.md#crossing-certificates) also applies at that size. The [interval check](../verification/README.md) treats these finite bounds separately from the limits.

## Make every interaction weak

The exact finite schedule starts with a large odd rotation. Instead, keep the same initial qubit and use settings $`m+1,\ldots,m+n`$ for $`m=\lceil\sqrt n\rceil`$. Skip only settings. No inputs are added or discarded before the first step. Now $`\sin^2 U_j\le\sin^2 D_j\le q^2+1/j`$ by $`(1-q^2)^{-j}\ge1+jq^2`$. Both angles are uniformly $`O(n^{-1/4})`$ and the centering angle is $`O(n^{-1/2})`$.

For differences of two trajectories the additive term cancels. The linear map is a scaled rotation followed by scaling the second coordinate by $`\cos D`$. Its norm is at most one. Comparing the actual start with the reference point $`R(S_m,H_m)`$ costs at most $`R\sqrt{2(1-H_m)}\le q\sqrt{2m}`$ in final bias. This tends to zero. The reference ends at $`R(S_{n+m},H_{n+m})`$. As $`nq^2\to v^2/4`$ and $`R\to r`$, both schedules give the same limiting bias.

## Two strict margins

Energy counting is unrestrictedly optimal for the population experiment and needs only classical storage. Its score tends to $`G(kv)=2\Phi(kv/2)-1`$. At the early time,

```math
\begin{aligned}
\liminf D_A^{\mathrm{mem}}(n,t_n(3))
&\ge r\sqrt{1-e^{-9/4}}>0.944887,\\
G(3k)&\lt 0.942633 .
\end{aligned}
```

At the late time the [fidelity ceiling](joint.md#upper-bound-for-the-tilt) for every joint detector gives

```math
\begin{aligned}
\limsup D_A^{\mathrm{mem}}(n,t_n(1/2))
&\le\sqrt{1-e^{-1/16}}\lt0.24615,\\
G(k/2)&>0.24856 .
\end{aligned}
```

These inequalities imply both claimed margins for all sufficiently large $`n`$. Continuity follows because every fixed protocol has the same trace-distance modulus of continuity in the input pair, which also bounds the supremum. A crossing therefore occurs in the interval of length $`\log 6`$.

With only one persistent **level**, the [classical-record theorem](blocks.md#from-likelihoods-to-order) at group cap one gives $`G(v)\lt G(kv)`$ at both times. This proves minimality for optimized scores. Deliberately worsening a test can change an ordering. The result leaves the unrestricted one-qubit optimum and its time-zero ordering open. It does not require that a qubit retain all the information in the batch.
