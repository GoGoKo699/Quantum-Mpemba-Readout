# Which preparation is closer to equilibrium?

[Overview](../README.md) · [Collective proof](joint.md) · [Block proof](blocks.md) · [Attribution](../references/README.md)

A qubit forgets every component of its initial Bloch vector at the same rate. A coherent tilt and a population error therefore keep their one-copy order forever. Can independent copies reverse it? The operational question is how successfully a detector can distinguish the evolving preparation from the thermal bath.

## Two separate binary tests

Use units of the mean time between resets. For each qubit the interaction-picture channel is

```math
\begin{aligned}
\tau &= (I+rZ)/2, \\
T_t(\rho)&=e^{-t}\rho+(1-e^{-t})\tau .
\end{aligned}
```

At unit Poisson rate swap the system with a fresh thermal qubit of the same Hamiltonian and discard the old qubit. With energy Hamiltonian $`-Z/2`$, the Gibbs polarization is $`r=\tanh(\beta/2)`$. Independent reset clocks give the product channel. This dynamics is completely positive, trace preserving and Markovian. Each traceless one-site operator has generator eigenvalue $`-1`$. Products can have higher decay rates.

Write $`\rho(x,y,z)=(I+xX+yY+zZ)/2`$ and fix

```math
\begin{aligned}
r &= 999/1000,\qquad s=\sqrt{1-r^2},\\
a &= 1/25,\qquad k=1267/1000,\\
A &= \rho(a,0,r),\\
B &= \rho(0,0,r-k s a).
\end{aligned}
```

Both states are faithful since $`a\lt s`$ and $`0\lt r-ksa\lt1`$. For each known choice $`P=A,B`$, a fresh experiment receives either $`T_t(P)^{\otimes n}`$ or $`\tau^{\otimes n}`$, with equal priors. The time, signs, axes and parameters are known. There is no access to reset records, previous times or a purification. Optimize the detector separately for each experiment. We never ask it to tell A from B.

The score is twice the best probability of success minus one. For joint operations this is the half trace norm

```math
D_P(n,t)=\tfrac12\big\|T_t(P)^{\otimes n}-\tau^{\otimes n}\big\|_1.
```

Larger score means farther from equilibrium. For a cap $`m`$, write $`D_P^{[m]}`$ for the supremum of the total variation distance of classical records. At each step a detector may jointly measure any group of up to $`m`$ unused qubits, using arbitrary fresh ancillary systems. It consumes this group. Only the classical record passes to the next step. Choices of groups, measurements and stopping may depend on the whole record. There is no quantum memory or shared entanglement across groups. The cap measures the largest group, with no restriction on its internal circuit. All scores are nonincreasing in time since a later channel can be simulated inside each measured group.

## Reversal theorem

For one qubit the scores are $`a e^{-t}/2`$ and $`k s a e^{-t}/2`$, respectively. A stays farther at every finite time. To resolve the transition from nearly perfect to poor discrimination with many copies, set

```math
v=a\sqrt n\, e^{-t},\qquad
t_n(v)=\log(a\sqrt n/v),\qquad
G(v)=2\Phi(v/2)-1,
```

where $`\Phi`$ is the standard normal CDF. Hold the bath and preparations fixed. For each fixed $`v>0`$, the time is nonnegative for large enough $`n`$.

**Joint readout.** A is farther at time zero for all $`n\ge5027`$. In the transition window,

```math
\begin{aligned}
\liminf_{n\to\infty}(D_A-D_B)(n,t_n(3)) &> 0.0023,\\
\liminf_{n\to\infty}(D_B-D_A)(n,t_n(1/2)) &> 0.0023.
\end{aligned}
```

The observations are separated by $`\log 6`$ in physical time units. Continuity forces a crossing for every sufficiently large system. [Finite spin bounds](joint.md) also certify it at a million qubits. A threshold on distinguishability chosen between the two late scores is reached earlier by A, despite its larger initial distance. This is a Mpemba effect in operational distance. A has thermal populations and excess coherence, so the comparison is between preparations, not two initial temperatures.

**Classical feedback between groups.** For every sequence $`1\le m_n\le n`$ with $`m_n/n\to0`$, the [optimal block scores](blocks.md) satisfy

```math
\begin{aligned}
D_A^{[m_n]}(n,t_n(v))&\longrightarrow G(v),\\
D_B^{[m_n]}(n,t_n(v))&\longrightarrow G(kv).
\end{aligned}
```

Since $`k>1`$, B is farther throughout this limiting window. In fact the positive part of the optimized A-minus-B gap converges to zero uniformly over all nonnegative times. Any sequence of caps whose optimized scores reproduce both signs with fixed positive margins needs $`m_n=\Omega(n)`$. The full batch suffices. We leave the required fraction undetermined.

**One persistent qubit.** Feed one arrival at a time to a receiver with a noiseless two-level memory and free classical storage. The [centered tilt test](memory.md) recovers the two signs with asymptotic margins above 0.00225, even with uniformly weak gates. Its limiting early bias is $`r\sqrt{1-e^{-9/4}}`$. The classical-record result with group cap one proves that two persistent levels are minimal for this reversal of optimized scores.

## Why grouping matters

The population test is classical even with the most powerful detector. In contrast, the tilt affects how a large spin points. Its direction can separate the two states more than a measurement of one spin component predicts. The gain depends on the remaining tilt. Early in the window it outweighs the population signal. Later even the fidelity bound forbids that ordering. All sublinear groups retain the ordinary Gaussian test along the known direction.

The bath polarization is essential to this example. At $`r=0`$ the equilibrium is invariant under every unitary. Rotate each initial vector to the same axis. A depolarizing channel then takes the longer vector to the shorter while preserving equilibrium, certifying a fixed order at every size and cap. At the opposite endpoint a pure bath would invalidate the full-rank likelihood argument.

The result concerns optimal discrimination with a single batch per decision. It does not preclude inferring a crossing from separately calibrated data or designing a nonoptimal statistic that crosses. No larger single-qubit relaxation exponent, circuit efficiency or universal crossing for arbitrary distance measures is claimed.

## [A finite noise ceiling for any one-qubit receiver](replacement-limit.md)

A quantitative comparison with a Gaussian test excludes a nonvanishing reversal for every one-qubit receiver above a finite constant expected replacement count.

## [Can a midpoint decision preserve the thermal reversal?](restart-readout.md)

A one-qubit receiver that records one classical bit halfway through the stream retains both strict Mpemba orderings at unflagged replacement probability 0.004/n per gap.
