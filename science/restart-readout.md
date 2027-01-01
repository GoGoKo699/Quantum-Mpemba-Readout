# Can a midpoint decision preserve the thermal reversal?

**A one-qubit receiver that records one classical bit halfway through the stream retains both strict Mpemba orderings at unflagged replacement probability 0.004/n per gap.**

Use the [two binary tests](README.md) at bath polarization r = 0.999, population multiplier 1.267 and early parameter v = 3. Set c = 0.004 in the [replacement model](replacement-limit.md). At late parameter 1/2 the joint tilt ceiling is already strictly below the population bias. It suffices to beat 0.942633 early. By continuity the optimal threshold will then be strictly larger than 0.004.

## Save a decision and restart

Split n arrivals into equal halves, ignoring the last if needed. Run the [two-angle receiver](memory.md) separately on each half, restarting its settings at index one. Its angles still use the original n. Read the first qubit along X, store sign y and initialize afresh at the next arrival. Use y to choose a tilted readout on the second qubit.

Center the inputs as in that receiver. In the analysis replace both longitudinal entries by their mean w. Each change is O(1/n) and both states have eigenvalues bounded below by a fixed positive constant for large n. For Bloch vectors a and b, qubit infidelity is one quarter of the squared distance between the augmented unit vectors (a,√(1−|a|²)) and (b,√(1−|b|²)), hence O(1/n²). Multiplying squared fidelities and using the trace-distance bound costs o(1) for the whole experiment. The physical controls are unchanged.

In the symmetric calculation the two memory states after a half have Bloch vectors (±x,0,h). This follows from the real parity-preserving gates and sign reversal by Z on both qubits. The coordinates include the unflagged resets, which scale the vector by 1−c/n per gap. Given y = ±1 the posterior sign imbalance is yx. The second binary Helstrom test uses the Pauli axis proportional to (x,0,yxh). Its weighted difference has scalar coefficient yx and vector (x,0,yxh), with common factor 1/2. The achieved total bias is

> √(x² + h²x²).

The coordinates defining this axis are computed before the experiment.

## The cost of an interruption

In the [gate recurrence](memory.md) the noiseless pair after step j is R times (Sⱼ,Hⱼ), of norm R. The linear part of update j is a scaled rotation followed by a contraction on the second coordinate. Its norm is at most

> √(cos²Uⱼ + q² sin²Uⱼ).

The cosines are Sⱼ₋₁/Sⱼ. For j > δn with fixed δ > 0 the sine squared is O(1/n) and q² = O(1/n). Each norm is therefore at most the cosine plus O(1/n²). Every product over such a suffix is at most the telescoping cosine product plus o(1), uniformly over starting positions. Earlier products have norm at most one.

Subtract the noiseless trajectory from the noisy one. Each gap inserts a vector of norm cR/n, the missing fraction of the noiseless vector, and contracts the previous discrepancy. Sum propagated insertions up to the midpoint, then send δ to zero. The Euclidean error in (x,h) is at most E + o(1), where H = exp(−9/16), S = √(1−H²) and

> E = (cr/S) ∫₀^(1/2) √(1−exp(−9t/4)) dt  
> = (8cr/9) [atanh(S)/S − 1] < 0.001472.

Here nq² → 9/4 and the integral uses the substitution u = √(1−exp(−9t/4)). No interruption flag is supplied.

Set X = rS and Z = rH. Lower bound the first imbalance by X−E in the limit. The map taking the second vector to (x,(X−E)h) has norm one. Thus the limiting lower bias is at least

> √(X² + (X−E)² Z²) − E > 0.94276.

For instance 0.820973 < X < 0.820974 and 0.569213 < Z < 0.569214 suffice. One can bound exp(−9/16) by alternating terms through orders 13 and 14, and atanh(S)/S through S^120 with tail at most S^122/(123(1−S²)). This beats the limiting population test, which uses only classical counts. The protocol uses free classical records, calibrated operations and one coherent qubit at a time.

## A reproducible check

Iterate the symmetric recurrence for 100,000 inputs with and without a midpoint decision. The proof separately controls the physical unequal longitudinal coordinates. Run `python3 verification/check_restart_readout.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_restart_readout.py)
