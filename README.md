# A quantum Mpemba effect visible in joint readout

**Can a detector change which of two preparations appears to thermalize first?** Give each qubit the same chance per second of being replaced by a thermal qubit. All three Bloch components relax at one rate. An initial tilt away from the energy axis stays farther from equilibrium than a particular population error on every individual qubit.

Measure many independent qubits together and the order **reverses**. A detector that measures only a vanishing fraction at a time and retains just classical outcomes misses the reversal. **One persistent qubit restores it**, even with one fresh input at a time.

## The two tests

In separate experiments, distinguish each known preparation from equilibrium with equal prior probabilities. The score is twice the optimal success probability minus one. Higher scores mean greater distance. The example uses a fixed bath polarization of 0.999.

| Joint readout on a million qubits | Tilt | Population error | Closer to equilibrium |
|---|---|---|---|
| Earlier, at time ln(40/3) | Above 0.94413 | Below 0.93220 | Population error |
| Later, at time ln(80) | Below 0.24615 | Above 0.24685 | Tilt |

Time is in units of the mean time between resets. The [theorem](science/README.md) proves that both signs persist with nonzero margins as the batch grows, at times separated by ln(6) in the thermalization window.

For the population error, count spins in the energy basis. To detect the tilt, [measure total spin and compare two directions within each spin sector](science/joint.md). This supplies the early lower bound. At the later time, a fidelity inequality rules out every possible joint measurement beating the population score.

With only classical information passed between groups of $`o(n)`$ qubits, the [best tests](science/blocks.md) instead give the larger score to the population error throughout the limiting window. The cost is the largest coherent measurement group. The speed comparison concerns distinguishability from the bath, not an increased microscopic decay rate.

## What can one qubit remember?

[Quantum Purification Memory](https://github.com/GoGoKo699/Quantum-Purification-Memory) shows how to accumulate a binary signal by rotating two pairs of basis states. Center the tilt and equilibrium hypotheses around the energy axis, couple each arrival to a single memory qubit and read that qubit once. The [streaming test](science/memory.md) reaches a limiting early score of 0.944888 to six decimals, above the population score of 0.942632. Later, even a detector holding every input loses that advantage. Both optimized margins exceed 0.00225 for all sufficiently large batches.

## Can a midpoint decision preserve the thermal reversal?

A one-qubit receiver that records one classical bit halfway through the stream retains both strict Mpemba orderings at unflagged replacement probability 0.004/n per gap.

[Derivation](science/restart-readout.md) · [Worked connection](learning/bridge.md) · [Finite check](verification/check_restart_readout.py)

## Reading and reproduction

- [Model, theorem and interpretation](science/README.md) · [Proof for joint measurements](science/joint.md) · [Proof for adaptive groups](science/blocks.md)
- [From binary tests to spin sectors](learning/bridge.md) · [30 milestones](learning/milestones.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

Run from the repository root with Python 3.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The [verification guide](verification/README.md) explains the interval enclosures, direct finite-spin calculation and joint likelihood check.

## A finite noise ceiling for any one-qubit receiver

A quantitative comparison with a Gaussian test excludes a nonvanishing reversal for every one-qubit receiver above a finite constant expected replacement count.

[Derivation and scope](science/replacement-limit.md) · [Worked example](learning/bridge.md#replacement-limit) · [Finite check](verification/check_replacement_limit.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
