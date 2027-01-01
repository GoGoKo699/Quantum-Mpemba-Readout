# Checking the order reversal

From the repository root, run Python 3 with assertions enabled.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

Expected output from [the script](check.py) with [mpmath 1.3.0](requirements.txt) follows.

```text
Initial order certified for n >= 5027
Interval inequalities passed at count threshold 541
Interval inequalities passed at count threshold 507
Dense and spin-sector distances agree for n = 2, 3, 4
Joint score and likelihood remainder checks passed
```

The first calculation compares the Chernoff and squared fidelity bounds at time zero. For the [joint proof](../science/joint.md), the next two calculations use 40-decimal-place interval arithmetic. They check both limiting margins and the earlier and later inequalities at a million spins. The normal score is the error function at its argument divided by the square root of eight. Its alternating series has decreasing term magnitudes here. The last retained term and zero bound the uncertain final contribution after the previous partial sum. For the finite binomials, each proposed integer threshold must bracket the real crossover together with its successor. The script sums the masses up to that threshold. The exponent 995000 comes from a bath polarization of 0.999 minus twice 0.002, times the sample size.

The remaining calculations use high-precision floating point. A less polarized bath allows higher spin excitations to matter. Compare dense tensor powers directly with exact spin-sector exponentials at sizes 2 through 4, to absolute tolerance 10⁻³⁵. The last check projects a two-qubit product onto a rotated Bell basis and computes the score and the nonlinear remainder from outcome probabilities. It tests the [group likelihood bounds](../science/blocks.md) for one entangled measurement.

The inequalities at a million spins are bounds on optimal scores. No million-spin matrix is diagonalized. These checks do not prove convergence, the uniform adaptive result or properties of the underlying numerical library.

The same interval loop checks the [one-qubit test](../science/memory.md) independently of the spin lower bound. It encloses the early limiting bias above 0.944887 and the limiting population score below 0.942633. It subtracts the interval bounds at both times and requires margins above 0.00225. At one million copies the explicit unshifted circuit gives a bias between 0.94488 and 0.94490 early and between 0.24589 and 0.24591 late. The late upper bound for the optimized score still comes from fidelity. The [matrix test](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/88af17404b96f02c1b0d79f72ff7ad92645c6fae/verification/check_parity.py) separately evolves both actual hypotheses.

## A finite noise ceiling for any one-qubit receiver

[Proof](../science/replacement-limit.md)

Run `python3 verification/check_replacement_limit.py` from the repository root using Python 3.10 or later. The test enumerates every replacement mask through ten inputs and checks the squared segment-length identity and the separation of the limiting scores at a conservative finite coefficient. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

## Can a midpoint decision preserve the thermal reversal?

From the project root run `python3 verification/check_restart_readout.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/restart-readout.md) explains the finite example and its limits.
