# Where the result sits

[Scientific map](../science/README.md) · [Structured bibliography](references.bib)

## Relaxation and diagnostics

[Kastoryano, Reeb and Wolf, Proposition 9](https://arxiv.org/abs/1111.2123) gives the cutoff location for primitive tensor-power dynamics optimized over separable inputs. At unit gap this centers the transition on half the logarithm of the sample size. Our two prescribed inputs share that leading time. The relevant comparison takes place **inside** the transition, where a fixed shift in time changes the test.

[Choquehuanca and coauthors](https://arxiv.org/abs/2607.12163) study an observable witnessing relaxation-order changes, including a qubit with generalized damping. [Saliba, Pereira and Drumond](https://arxiv.org/abs/2512.13509) analyze mechanisms including collective decay and decoherence-free states. [He](https://arxiv.org/abs/2610.36663) shows how different diagnostics can give different late orders in a driven oscillator with equal real decay rates. These works motivate keeping both the dynamics and the definition of distance explicit. Here the baths are independent. Each detector answers the same binary question, and the changed resource is how many systems can enter a measurement together. The one-copy trace order never changes.

## What the joint proof uses

The [Watrous text](../learning/bridge.md) supplies the operational trace distance and fidelity inequalities. [Audenaert and coauthors](https://arxiv.org/abs/quant-ph/0610027), Theorem 1, give the trace inequality used at time zero. With the exponent one half it implies the affinity bound directly, without a large-deviation approximation.

The spin-sector structure and the displacement of a nearly aligned ensemble are established in [Guţă and Kahn](https://arxiv.org/abs/quant-ph/0512075), especially Theorem 1.1 and the section on state discrimination. [Kahn and Guţă](https://arxiv.org/abs/0804.3876) separate spectral and rotational fluctuations in the wider finite-dimensional model. The Gaussian limit of rotating qubits is prior work. Our direct argument bounds the two scores against each other at explicit times, including finite size, without replacing the finite-temperature state by a pure state without an error estimate.

## Why the readout restriction matters

[Calsamiglia and coauthors](https://arxiv.org/abs/1004.5522) bound mixed-state discrimination by local operations and classical communication. [Higgins and coauthors](https://arxiv.org/abs/1012.3525) compare fixed, adaptive and collective tests for many copies. Fixed-hypothesis error exponents alone do not settle a comparison where both alternatives approach a faithful null at inverse square-root scale.

The reverse preparation of a state pair and completion of a conditional variance budget have close precedents in [the phase-noise likelihood proof](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/d781a35517c71dff35def3ba9cc77ea4719cff81/science/converse.md). Its hidden correlations and immediate readout differ from this product problem. Here a fourth moment and an orthogonal product expansion handle **every** group size negligible relative to the batch, with an information ceiling imposed after the physical measurement. A different [total-spin test](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/5fa10529ed23ebdb8e763760ba96ed47468015e3/science/iid.md) averages a hidden axis and charges persistent quantum memory. In the group theorem the axes are known and a classical record is the only link between groups.

The contribution is the coexistence of a strict many-copy reversal and one fixed limiting order for all sublinear group caps in the same independent reset model. This comparison identifies relevant precedents and proof dependencies without claiming an exhaustive priority search.

## Persistent quantum memory

The [streaming exchange](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/b1593edecc18080125c512b78cd61353dc9d5eef/science/noisy-stream.md#two-scalar-coordinates) transfers coherence to a retained qubit. The [two-plane calculation](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/88af17404b96f02c1b0d79f72ff7ad92645c6fae/science/parity.md) gives the exact bias and an optimal schedule within a specified circuit family. Its [source comparison](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/88af17404b96f02c1b0d79f72ff7ad92645c6fae/references/RELATED_WORK.md#binary-compression) distinguishes pure-message compression and earlier noisy receivers. The present [memory theorem](../science/memory.md) centers the actual unequal-spectrum pair and combines this bias with the population test, the late ceiling and the classical-record converse. It uses no guarantee about purifying an unknown direction.
