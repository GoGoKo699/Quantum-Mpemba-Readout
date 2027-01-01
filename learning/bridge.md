# From discrimination to a thermalization test

Use **John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/)**, Cambridge University Press, 2018. Section and theorem numbers below refer to the author's standard-layout chapters. Follow the [milestone map](milestones.md) alongside this bridge.

## A detector as a distance

Read [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), Section 3.1.1, especially Theorem 3.4. With equal priors the operator to be separated into positive and negative parts is half the difference of the two density operators. If a detector succeeds with probability 0.8, the bias used here is 0.6. For one Bloch displacement of length $`a`$, the difference has eigenvalues $`\pm a/2`$, so its bias is $`a/2`$. This fixes every factor of two in [the comparison](../science/README.md).

For a diagonal pair the optimal projector simply selects the outcomes more likely under the alternative. In the population test, one additional minority result multiplies the likelihood ratio by the same factor each time. Thus a [count threshold](../science/joint.md#energy-counts) implements the projector with independent local measurements. The tilted pair does not share that energy basis.

## Why a small tilt can matter

In Chapter 3, Section 3.2.1 and Theorem 3.33, the book uses root fidelity. Square it to get our $`F`$. Across independent copies this quantity multiplies. A one-site loss of order $`1/n`$ therefore leaves a nontrivial product. The [upper bound](../science/joint.md#upper-bound-for-the-tilt) uses this at the later time. It controls what any detector can do, so a separate argument is required for the earlier lower bound.

Read [Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf), Sections 7.1.1–7.1.2. Two identical mixed spins commute with the swap as a pair, but their joint state generally has positive weight in the antisymmetric singlet. Restricting the whole experiment to the symmetric sector would lose that probability. Instead [resolve total spin](../science/joint.md#a-joint-measurement-with-a-lower-guarantee), retaining all sectors. Within each sector, near-polarization makes a comparison of two directed spins accurate with a bounded loss.

## What the measurement constraint adds

Compare two allowed one-spin choices under the tilt. An energy measurement has exactly the same population law as equilibrium. A transverse measurement produces a small signed bias. A policy could toss a coin to choose between them for the entire batch. Its conditional sensitivity would then depend on the coin even as the batch grows.

This illustrates why replacing the whole experiment by a single normal distribution requires proof. [The block analysis](../science/blocks.md) first bounds the rare outcomes and the attainable variance, then gives a hypothetical observer extra data to fill precisely the missing variance. Forgetting the extra data is always allowed. The resulting upper bound is attained by measuring the transverse component alone. The probability estimates, thermal spin comparison and reversal are worked out in the project beyond the book's background material.

## Why one qubit changes the answer

Read [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), Section 2.2, on quantum channels. Compare two ways to end each arrival. A measured classical label fixes the conditioning in the group proof. A retained qubit can still have off-diagonal entries. Conjugate by a two-qubit rotation and trace out just the specimen. Which terms in the new transverse component would disappear if you dephased the memory first?

In the [centered test](../science/memory.md#center-the-actual-pair), draw the segment between the two hypotheses. Its midpoint lies on the new longitudinal axis, but its endpoints have different heights. Use Theorem 3.4 to check the sign of the decision and distinguish the achieved bias from the optimal score. In the update, follow the difference of the transverse components and the sum of the heights. This explains why unequal heights can cancel in the score even though the two input spectra differ.

<a name="replacement-limit"></a>

## A finite noise ceiling for any one-qubit receiver

Why does an unobserved replacement permit a block converse, even if the receiver has already written classical data about earlier inputs?

**Solution.** A complete replacement traces out the incoming qubit. Conditional on any earlier record, the next segment starts in the fixed maximally mixed state. Each segment and its instrument outcomes can therefore be modeled as one group measurement. For an upper bound the entire mask can even be given to the simulator.

[Full argument](../science/replacement-limit.md) · [Check the calculation](../verification/check_replacement_limit.py)

## Can a midpoint decision preserve the thermal reversal?

After a positive first measurement, the prior odds for the two signs change. The second receiver should tilt toward the favored sign. Compare its gain with the loss incurred by halving the coherent storage time.

[Follow the argument](../science/restart-readout.md) · [Check the example](../verification/check_restart_readout.py)
