# From one thermal qubit to a collective reversal

The first 12 milestones assemble a physical test, a way of measuring its power and a representation of many identical spins. The next 18 put these together in the joint, group and memory arguments. [The bridge](bridge.md) explains the Watrous sections below. For probability arguments beyond that source, follow the linked proof directly.

## Background and preliminaries

### M01 · What does a thermal qubit encode?

Translate the energy splitting into two populations and a polarization. The smaller population will set the statistical cost of detecting a change. Start with the [bath model](../science/README.md#two-separate-binary-tests).

### M02 · Where can the same population hide different physics?

From M01, locate a coherent tilt and a change of energy on the Bloch ball. Check positivity using the whole vector, then identify the spin component sensitive to each. See [the preparations](../science/README.md#two-separate-binary-tests).

### M03 · Why is there one local rate?

From M01–M02, condition on whether a reset occurred. Recover the affine trajectory and explain how independent clocks generate higher product rates. See [reset dynamics](../science/README.md#two-separate-binary-tests).

### M04 · What would a detector actually decide?

From M02, specify two binary experiments and their priors. Use Watrous Section 3.1.1 to convert optimal success to the [distance convention](../science/README.md#two-separate-binary-tests). Comparing the alternatives directly would answer a different question.

### M05 · Can either distance increase during cooling?

From M03–M04, simulate the later observation by locally resetting earlier inputs. Show why a crossing still permits two individually decreasing curves. See [the detector model](../science/README.md#two-separate-binary-tests).

### M06 · When is counting sufficient?

From M04, diagonalize a commuting pair. Use the monotone likelihood ratio to compress the whole record to a threshold event, as in [energy counts](../science/joint.md#energy-counts) and Watrous Section 3.1.1.

### M07 · How small a shift survives counting noise?

From M06, compare the change in mean minority count to its standard deviation. Identify inverse square root size as the scale of a nontrivial binary decision. See [the binomial limit](../science/joint.md#energy-counts).

### M08 · Why square the fidelity?

From M04, translate Watrous Section 3.2 and Theorem 3.33 into an upper limit on discrimination. Explain how tensor products amplify a small one-site loss. See [the tilt bound](../science/joint.md#upper-bound-for-the-tilt).

### M09 · What does permutation symmetry preserve?

From M02 and M04, distinguish symmetric vectors from operators unchanged by permuting qubits. Use Watrous Sections 7.1.1–7.1.2 and [the spin decomposition](../science/joint.md#a-joint-measurement-with-a-lower-guarantee) to explain why several spin sectors can matter.

### M10 · Which way does a large spin point?

From M09, identify the largest magnetic number within a fixed spin sector. Relate the squared overlap after rotating this vector to a product of spin-half overlaps. See [the highest-weight comparison](../science/joint.md#a-joint-measurement-with-a-lower-guarantee).

### M11 · How does feedback change the sample?

From M04 and M06, condition on past classical outcomes. Explain why the untouched copies still have a product law under either fixed hypothesis, and why a carried quantum system changes the argument. See [conditional group testing](../science/blocks.md#one-group-conditioned-on-the-past).

### M12 · What is held fixed in a fair comparison?

Combine M03, M05, M07–M11. Specify a time window with nontrivial testing power, two known preparations and a common resource constraint. Relate these choices to the [reversal theorem](../science/README.md#reversal-theorem).

## Narrative and innovation

### M13 · Can the one-copy order ever change?

From M12, compute the two lengths relative to the bath. Explain why their ratio stays fixed even though they encode physically different errors. See [the single-copy baseline](../science/README.md#reversal-theorem).

### M14 · How does the initial many-copy order follow?

From M08 and M13, compare an affinity lower bound to a squared fidelity upper bound. Identify why the resulting positive gap can still be experimentally uninformative at large size. See [before relaxation](../science/joint.md#before-relaxation).

### M15 · Which observation times resolve a crossing?

From M07 and M14, hold the scaled transverse component fixed. Derive the logarithmic time shift separating the two observations and the direction in which the signal decreases. See [the time variable](../science/README.md#reversal-theorem).

### M16 · What curve does the population test follow?

From M06–M07 and M15, standardize the moving binomial threshold under both laws. Explain why the population change contributes the extra factor k. See [energy counts](../science/joint.md#energy-counts).

### M17 · When can no joint detector rescue the tilt?

From M08 and M16, expand the single-site squared fidelity and then take its product. Compare its limiting slope to the population test for the [late-time constraint](../science/joint.md#upper-bound-for-the-tilt).

### M18 · How close to a directed spin is each sector?

From M09–M10 and M15, derive the geometric excitation weights for the two Bloch lengths and bound the cost of retaining only the highest weight. See [the sector argument](../science/joint.md#a-joint-measurement-with-a-lower-guarantee).

### M19 · What if the two sector probabilities differ?

From M04 and M18, diagonalize the weighted difference in a two-dimensional span. Check the result for spin one half. This turns the [rotated overlap](../science/joint.md#a-joint-measurement-with-a-lower-guarantee) into a measurable lower bound.

### M20 · Why can small spins be discarded?

From M18–M19, bound total spin from below using magnetization along each state's own axis. Explain why this probability calculation does not give the detector access to the hidden answer. See [the concentration step](../science/joint.md#a-joint-measurement-with-a-lower-guarantee).

### M21 · Is the sign change larger than the approximation error?

From M16–M20, compare the early lower and late upper bounds to the population curve. Interpret the [finite and limiting margins](../science/joint.md#crossing-certificates) and the [interval checks](../verification/README.md).

### M22 · How can arbitrary measurements be analyzed by classical labels?

From M11 and M15, turn the relative perturbation into two laws with a common preparation map. Explain why only the outcome, rather than its hidden labels, can be scored. See [the conditional likelihood](../science/blocks.md#one-group-conditioned-on-the-past).

### M23 · Why do rare outcomes remain harmless?

From M22, use centered independent labels to cancel cross terms. Compare the squared remainder with the fourth moment of the linear score. See [the product expansion](../science/blocks.md#one-group-conditioned-on-the-past).

### M24 · Which variance can the physical detector attain?

From M22, differentiate a measured probability and apply Cauchy–Schwarz with the symmetric logarithmic derivative. Compare the resulting [physical bound](../science/blocks.md#the-physical-score-ceiling) to the variance available from full labels.

### M25 · Where does the group-size assumption enter?

From M23–M24, sum squared group sizes over one adaptive path. Show why the nonlinear log-likelihood terms vanish for a sublinear cap and why a full batch escapes. See [variance completion](../science/blocks.md#completing-the-variance).

### M26 · What if different histories have different information?

From M24–M25, consider randomly selecting the energy or transverse basis. Add the missing conditional Gaussian variance in a more informative comparison experiment. See [the augmented reports](../science/blocks.md#completing-the-variance).

### M27 · Why does the augmented experiment have a normal limit?

From M25–M26, telescope the characteristic function with the variance correction. Identify the moment that controls the summed error over a random sequence of measurements. See [the score limit](../science/blocks.md#completing-the-variance).

### M28 · Does the upper comparison give the actual optimum?

From M16 and M27, integrate the positive part of the likelihood deficit under the null. Recover the same bias from independent transverse measurements. See [the attainable order](../science/blocks.md#from-likelihoods-to-order).

### M29 · Can an observer shift the window to avoid the bound?

From M17 and M28, analyze signals tending to zero and infinity. Use subsequences to infer the necessary linear group scale for a nonvanishing reversal. See [uniformity over times](../science/blocks.md#from-likelihoods-to-order).

### M30 · How little has to survive between arrivals?

Combine M13, M21 and M29. Center the hypotheses, derive the [one-qubit score](../science/memory.md#two-angles-per-arrival) and bound the cost of skipping settings. Compare the two margins with the cap-one obstruction. Explain how one local decay rate supports a joint crossing despite fixed optimal order with sublinear groups. Use the [unpolarized boundary case](../science/README.md#why-grouping-matters) and [related work](../references/README.md) to separate measurement resources from a change of dynamics or metric.
