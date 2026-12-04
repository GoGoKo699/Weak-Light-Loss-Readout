# Verification

From the repository root, run the standard-library checker with Python 3.10 or later.

```sh
python3 verification/check_loss_readout.py
```

Expected output, rounded to eight decimal places where shown:

```text
70 direct Fock checks passed.
eta=0.8: tagged 0.44032000, two-mode optimum 0.43922656
eta=0.875: tagged 0.54692841, two-mode optimum 0.52544193
eta=0.875: one tag 0.54242920, fixed pulse 0.53898005 (bound 0.53895117)
```

The program enumerates each lost-photon pair in the environment, accumulates the signal branches coherently within that pair and sums incoherently across distinct pairs. It separately accumulates vacuum probabilities and groups the records by the measured local sectors. It checks the total trace, the absence of vacuum in the retained tag records, the untagged sector comparison and direct phase slopes. Tag survival probabilities multiply the information per attempted slot. The one-tag calculation uses the two accepted record classes from its [proof](../science/one_tag.md). The fixed-pulse calculation evaluates the parity slope and offset separately in each sector using the pulse in [Implementation](../science/implementation.md).

The 70 binomial cases use initial bulk sizes 1 through 10 and seven link transmissions. The four-photon example uses its stated non-binomial bulk profile. These calculations check the finite preparations and readouts. The general positive-partial-transpose converse, uniform bound and limiting laws follow from the [scientific proofs](../science/README.md).

## Four auxiliary photons

Run the standard-library checker for three binomial bulk photons and four auxiliary photons at power transmission $`7/8`$.

```sh
python3 verification/verify_tag_masks.py
```

The checker lists all sixteen masks in order $`A_1,A_2,B_1,B_2`$, where 1 denotes a surviving photon. It evaluates the vacuum and both signal amplitudes for the Bell readout, including their coherence after tracing the lost legs. When a mask leaves no complete Bell pair, the receiver keeps the record in which every bulk photon survives. The scores include every slot.

| Tag | Probability of a usable Bell pair | Fisher information per slot divided by source brightness |
| --- | --- | --- |
| Two independent Bell tags | $`3871/4096`$ | $`2947399/4194304`$, approximately $`0.7027146816`$ |
| One Bell pair per opposite-arm connection | $`3969/4096`$ | $`2968665/4194304`$, approximately $`0.7077848911`$ |

The checker also tests two dual-rail encodings under opposite-arm pair survival. For the repetition tag, a vacuum-free readout leaves orthogonal loss-environment states for the two signal locations. The four-qubit W tag has a vacuum-free and phase-coherent record with conditional probability $`1/4`$ for either signal arm. The [auxiliary-threshold proof](../science/auxiliary-threshold.md) gives the asymptotic bounds.

Run `python3 verification/verify_auxiliary_converse.py` to reconstruct the deep-loss vacuum constraints for coherent multimode amplitudes and check examples at the boundaries of the lemma. This finite regression tests the triangular step. The asymptotic converse follows from the proof.
