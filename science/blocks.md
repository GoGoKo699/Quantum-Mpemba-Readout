# Why sublinear groups keep a fixed order

[Theorem and physical model](README.md) · [Joint measurement](joint.md) · [Sources](../references/README.md)

Even a large joint measurement on one group can have rare outcomes with large likelihood ratios. A bound on Fisher information alone need not determine its testing power. We control these outcomes uniformly before combining the groups.

## One group conditioned on the past

For the tilted experiment the hypotheses on each qubit are $`\tau`$ and $`\tau+z H`$, with $`H=X/2`$ and $`z=v/\sqrt n`$. We allow $`v`$ to vary with $`n`$ in a bounded set and tend to a positive limit. Conditional on any preceding record, the policy chooses a size $`d\le m_n`$ and a POVM. Include any classical random seed in the record. All unused inputs retain the original product law under either hypothesis.

Throughout the proof, conditional expectations refer to the null. Let $`\Lambda`$ be the alternative-to-null outcome likelihood ratio for this group. For a continuous POVM use densities relative to its trace measure. Full rank makes the null density positive almost everywhere on the nonzero effects.

To control $`\Lambda`$, diagonalize $`K=\tau^{-1/2}H\tau^{-1/2}`$ with eigenvalues $`\kappa_i`$ and eigenvectors $`e_i`$. Draw label $`i`$ with probability $`p_i=\langle e_i,\tau e_i\rangle`$ and prepare the unit vector $`\sqrt\tau e_i/\sqrt{p_i}`$. This generates the null state. Multiplying each probability by $`1+z\kappa_i`$ generates the alternative with the same preparation. The mean label value is $`\mathrm{Tr}(H)=0`$, and its second moment $`c`$ is finite for fixed $`r\lt1`$. Explicitly $`K=X/s`$ in our example.

Take independent labels on the group and call the measured outcome $`Y`$. This representation gives

```math
\begin{aligned}
\Lambda &= \mathbb E\left[\prod_{i=1}^d(1+z\kappa_i)\mid Y\right]\\
&=1+z S+R,\\
S&=\mathbb E\left[\sum_{i=1}^d\kappa_i\mid Y\right].
\end{aligned}
```

Here the indices denote independent draws. Both $`S`$ and $`R`$ have zero mean given the past. Distinct nonconstant monomials in the product are orthogonal before conditioning since a label occurs just once in their cross term. Conditional Jensen therefore gives

```math
\begin{aligned}
\mathbb E R^2&\le (1+cz^2)^d-1-dcz^2=O((d/n)^2),\\
\mathbb E S^4&\le d\,\mathbb E\kappa_1^4+3d(d-1)c^2=O(d^2).
\end{aligned}
```

All constants are uniform over the policy and its history. The first estimate uses $`dz^2=O(1)`$ and remains valid far above $`d=\sqrt n`$. The hidden labels are a proof tool. Giving them to the detector would generally give too much information.

## The physical score ceiling

The actual measured score $`S`$ is the derivative of the outcome likelihood ratio at zero. The symmetric logarithmic derivative for one copy is $`X`$, since $`(X\tau+\tau X)/2=H`$. On $`d`$ copies let $`L=\sum_i X_i`$ and $`\rho=\tau^{\otimes d}`$. For a POVM density $`E_y`$ the derivative of the measured probability is $`\mathrm{Re}\,\mathrm{Tr}(E_y L\rho)`$. By Cauchy–Schwarz its square is at most

```math
\mathrm{Tr}(E_y\rho)\,\mathrm{Tr}(E_y L\rho L).
```

Divide by the null density, then integrate. Since $`\mathrm{Tr}(\tau X)=0`$ and $`X^2=I`$,

```math
I_d=\mathbb E S^2\le\mathrm{Tr}(\rho L^2)=d .
```

The value $`I_d`$ depends on the chosen POVM and record. In particular, classical randomization can prevent the total conditional information from converging to a constant.

## Completing the variance

Pad an early stop with discarded inputs, each treated as a size-one group with one outcome. Pad the number of stages to $`n`$ by zero-size stages. Thus the group sizes sum to $`n`$ on every path. Use subscripts $`j`$ for the stages and $`I_j`$ for their conditional score variances.

Under the null, $`\sum_j R_j\to0`$ in mean square by martingale orthogonality. Indeed,

```math
\sum_j\mathbb E[R_j^2+(z S_j)^4]
\le C\,\mathbb E\sum_j d_j^2/n^2
\le C m_n/n\to0 .
```

Consequently the largest absolute likelihood increment tends to zero in probability. Also $`\sum_j z^2(S_j^2-I_j)\to0`$ in mean square by the same fourth moment estimate, and $`\sum_j z^2I_j\le v^2`$. Cauchy–Schwarz drops the terms containing $`R_j`$ in the sum of squared increments. In the log expansion the cubic remainder is bounded by a constant times the maximum absolute increment times that bounded-in-probability sum of squares, on an event of probability tending to one. Hence under the null

```math
\sum_j\log\Lambda_j
=\sum_j zS_j-\tfrac12\sum_j z^2 I_j+o_P(1).
```

For an upper comparison, append a variance-one Gaussian report at each stage. It has mean zero under the null and mean $`z\sqrt{d_j-I_j}`$ under the alternative. Conditionally on the previous record it is independent of the real observation. Do not feed the artificial reports into the controls. Forgetting them exactly restores the original experiment, so their inclusion can only improve testing.

If $`Z_j`$ are these reports under the null, put

```math
\begin{aligned}
U_j &= zS_j+z\sqrt{d_j-I_j}\,Z_j,\\
V_j &= \mathbb E[U_j^2\mid\mathrm{past}]=z^2 d_j .
\end{aligned}
```

The augmented log likelihood is $`\sum_j U_j-v^2/2+o_P(1)`$. These martingale differences have $`\sum_j V_j=v^2`$ pathwise and $`\sum_j\mathbb E U_j^4=O(m_n/n)`$. The missing variance is paid for by a hypothetical experiment, never supplied as a physical resource.

For completeness, fix a real $`u`$. Conditional Taylor expansion of $`e^{iuU_j+u^2V_j/2}`$ gives one up to an error bounded by

```math
C_u\left(V_j^2+\mathbb E[|U_j|^3\mid\mathrm{past}]\right)
```

for bounded $`v`$. Summed expectations vanish by the fourth-moment bound and Cauchy–Schwarz. Telescoping the partial products costs at most an additional factor $`e^{u^2v^2/2}`$ since the variance sums are bounded. This proves convergence of the characteristic function of the score sum to the Gaussian one, $`e^{-u^2v^2/2}`$, interpreted at the limiting value of $`v`$.

## From likelihoods to order

For log likelihood $`L_*`$ the total variation distance is $`\mathbb E_0(1-e^{L_*})_+`$. This is the expectation of a bounded continuous function. Its limit in the augmented experiment is obtained with $`L_*=vZ-v^2/2`$ for a standard normal $`Z`$. Integrating up to $`Z=v/2`$ gives $`G(v)`$. Thus every policy has limiting upper score at most $`G(v)`$, including a sequence approaching the supremum.

Measuring each $`X`$ gives a fair sign under the null and a sign of mean $`z`$ under A. The same binomial argument as for [energy counts](joint.md#energy-counts) attains $`G(v)`$. For B, energy counts attain $`G(kv)`$. So the larger optimized bias always belongs to B at every fixed positive scaled signal.

To see uniformity of the positive A-minus-B gap bound, take any sequence of times and pass to a subsequence along which the scaled signal converges in the extended nonnegative line. At zero the fidelity upper bound forces A's bias to vanish. At infinity the energy-count separation in standard deviations diverges, and Chebyshev's inequality at the midpoint gives B bias tending to one. At finite positive values the preceding proof applies. Thus there is no subsequence with a positive limiting excess for A. In particular any fixed-contrast reversal requires group sizes bounded below by a positive fraction of the total along the claimed sequence.

The argument uses a faithful equilibrium at fixed polarization and classical records between disjoint groups. Carrying even one quantum system changes the conditional model. A [single noiseless qubit](memory.md) already suffices for the two orderings.
