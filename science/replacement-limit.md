# A finite noise ceiling for any one-qubit receiver

In the [two discrimination experiments](README.md) permit a single qubit and arbitrary classical records across arrivals. Independently in each gap replace the memory by the maximally mixed state with probability c/n, without a flag. Take n to infinity first at fixed c. Define A(c) to be the lower limit of the optimal early tilt bias at v = 3 minus the optimal population bias. There exists a finite positive c₀ such that

```math
A(c)>0\quad\Longleftrightarrow\quad 0\le c\lt c_0.
```

In particular every fixed c ≥ 10³² rules out reversal, even using the upper limit for the tilt. This deliberately loose ceiling is an existence bound. The exact coefficient remains open. The [midpoint decision](restart-readout.md) establishes a positive margin at c = 0.004.

At the late time v = 1/2 the [joint ceiling](joint.md) already gives the opposite strict ordering. At zero noise the [parity receiver](memory.md) has early margin greater than 0.00225. Coupling masks for two noise levels costs at most the absolute difference of their coefficients in total variation for each hypothesis. Hence the optimal bias changes by at most twice that difference by the triangle inequality. The best bias is nonincreasing since the cleaner link can simulate a dirtier one by independent extra replacements. The population bias is unchanged by energy counting. Thus the lower limit is continuous and nonincreasing. It remains to exclude a positive margin at some finite c.

## A quantitative version of the group bound

Fix an arbitrary partition into consecutive groups with fractions tⱼ of the inputs, keeping only a classical record between groups. Group measurements may depend on earlier results. Write B = v²/(1−r²) at the specified polarization. For 0 < h ≤ 1 the tilt bias is at most

```math
G(\sqrt{v^2+h})+\frac{10^4 B^{3/2}}h\sum_j t_j^{3/2}.
```

Here G is the [normal bias function](README.md). To prove this, condition on the past under the null. Write Λ for the group's likelihood increment and t for its fraction. Compare it to Y = exp(√u Z−u/2) with u = v²t and Z standard normal. Both have conditional mean one.

For Bt ≤ 1/10, the [score decomposition](blocks.md#one-group-conditioned-on-the-past) writes Λ−1 as a score of second moment at most u plus a remainder of second moment at most (Bt)². Indeed exp(Bt)−1−Bt ≤ (Bt)² here. Thus

```math
\mathbb E(\Lambda-1)^2\le \mathbb E(Y-1)^2+3(Bt)^{3/2}.
```

Both centered absolute third moments are at most 30 times (Bt) raised to 3/2. For Λ use conditional Jensen on the hidden product of d = nt independent factors 1 ± √(B/n) with fair signs, available for all sufficiently large n. With a = B/n its centered fourth moment equals

```math
(1+6a+a^2)^d-4(1+3a)^d+6(1+a)^d-3.
```

This is at most 80(Bt)² by expanding to first order, using d a² ≤ (Bt)², dropping the negative remainder, and bounding the two positive remainders by the exponential Taylor bounds at 7Bt and Bt. The analogous lognormal fourth moment exp(6u)−4exp(3u)+6exp(u)−3 obeys the same estimate. Taking the three-quarter power proves the claim.

## Smooth only the final decision

For s ≥ h put

```math
f_s(x)=\mathbb E(1-xe^{\sqrt s Z-s/2})_+ .
```

This convex function lies between zero and one. For x > 0 its derivative is minus the standard normal CDF at (−ln x−s/2)/√s. Thus x times its derivative has absolute value at most one by the defining expectation. Also x² times its second derivative equals the normal density at (ln x−s/2)/√s divided by √s. Differentiating again gives |x³ f‴| ≤ 3/h. The quadratic Taylor expansion of fₛ(xz) around z = 1 has error at most 32|z−1|³/h. For z ≥ 1/2 use the third derivative, and below 1/2 bound the function and the three Taylor terms separately.

Conditionally on any accumulated likelihood x, compare z = Λ with z = Y in this expansion. The linear terms cancel and the quadratic coefficient is nonnegative. The preceding moment estimates give

```math
\mathbb E f_s(x\Lambda)\le f_{s+u}(x)+10^4(Bt)^{3/2}/h .
```

The large-block case Bt > 1/10 follows trivially since both functions are bounded. This argument handles dependence on all earlier reports. Begin at the last group with s = h, where smoothing increases the hinge by Jensen. Iterate backward adding u for each group, using the uniform conditional estimate. At initial likelihood one the smoothed function is G(√(v²+h)), proving the bound.

## Average over interruptions

For fixed masks the receiver is a sequence of group measurements because each replacement traces the memory, leaving only a classical link and a known fresh state. This upper comparison also permits the simulator to know all interruptions. The expected sum of squared fractions is the probability that two independent uniformly chosen positions share a segment. Thus

```math
\mathbb E\sum_j t_j^2=\frac{n+2\sum_{k=1}^{n-1}(n-k)(1-c/n)^k}{n^2}
\le 1/n+2/c .
```

Cauchy–Schwarz and Jensen replace the sum of three-halves powers by at most the square root of the right side on average. With h = 1 and B < 4503 the limiting upper bound at c = 10³² is below 0.89, whereas G(3k) exceeds 0.94 for the fixed population multiplier k = 1.267. For large c choosing h = c to power −1/4 instead gives an excess above G(3) of at most order c to power −1/4, uniformly over instruments. Measuring each input along X supplies the corresponding classical lower limit. The quantitative comparison is what permits a finite fixed interruption coefficient rather than a diverging one.

## Check the example

Run `python3 verification/check_replacement_limit.py` from the repository root using Python 3.10 or later. The test enumerates every replacement mask through ten inputs and checks the squared segment-length identity and the separation of the limiting scores at a conservative finite coefficient. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/bridge.md#replacement-limit) · [Code](../verification/check_replacement_limit.py)
