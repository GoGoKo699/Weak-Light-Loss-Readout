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
