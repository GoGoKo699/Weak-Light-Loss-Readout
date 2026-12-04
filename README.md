# Weak-Light Loss Readout

**Can two separated receivers measure the phase of an unheralded photon when their shared optical reference has lost photons?** With one reference mode per station, only trials in which the entire reference survives contribute to the leading Fisher information. Adding a dual-rail tag photon at each station restores phase information from trials that lose part of the reference.

A source slot contains vacuum with probability 1 − ε and a delocalized signal photon with probability ε. The stations share a reference sent through independent pure-loss channels with equal power transmission η. They act locally within photon-number sectors and exchange classical records. Performance is the phase Fisher information per source slot, including vacuum and all losses.

The table reports the leading coefficient, obtained by dividing the per-slot Fisher information by ε and taking ε to zero.

| Reference | Exact limit or achieved result |
| --- | --- |
| One optical reference mode per station | Maximize <i>η</i><sup><i>N</i></sup> <i>h</i><sub><i>N</i></sub> over the initial photon count <i>N</i>, where <i>h</i><sub><i>N</i></sub> is the optimal lossless coefficient. |
| Three bulk photons and two tag photons at η = 7/8 | The local receiver achieves **0.54692841**. The one-mode-per-station optimum is **0.52544193** over all initial photon counts. |
| Three bulk photons and one tag photon at η = 7/8 | A tag at one station suffices for a coefficient of **0.54242920**. |
| Near-perfect transmission in the one-mode-per-station model | The optimal photon count grows as the inverse cube root of −log η. The deficit in the leading coefficient scales as the two-thirds power of −log η. |

At preparation each station coherently copies the parity of its bulk photon number to its tag. A detector combines that tag with its local signal occupation. The parity of the two records identifies an occupied source slot without recording which station received the signal. The tag preparation preserves the Schmidt coefficients of the shared bulk reference. The five-photon example counts tag losses and uses ideal local number-preserving controls.

With an auxiliary photon budget of logarithmic size, a correlated tag recovers the same leading phase precision as a receiver given the single-signal flag. At fixed transmission η, the sharp coefficient of log N in the auxiliary count is 2/log[1/(1−η)]. The tag accepts a surviving photon on each arm, including the two crossed masks missed by independent Bell pairs. The matching converse permits coherent auxiliary arm allocations. [Loss-Limited Quantum Phase Reference](https://github.com/GoGoKo699/Loss-Limited-Quantum-Phase-Reference) supplies the heralded bulk benchmark.

## Science

| Question | Reading route |
| --- | --- |
| What is supplied and what counts as a trial? | [Source, loss and measurement model](science/model.md) |
| Why can increasing the photon count fail? | [Exact two-mode limit](science/two_mode_limit.md) and [high-transmission law](science/high_transmission.md) |
| How do tags restore the phase information? | [Two tags](science/tagged_receiver.md) and [one tag](science/one_tag.md) |
| How many auxiliary photons recover the heralded precision? | [Sharp auxiliary threshold and all 16 erasure masks](science/auxiliary-threshold.md) |
| What local controls and detector accuracy are needed? | [Receiver implementation](science/implementation.md) |
| Which results come from earlier work? | [Related work](references/RELATED_WORK.md) |

See the [science overview](science/README.md) for the connected argument. The [learning route](learning/README.md) uses Bartlett, Rudolph, and Spekkens' review of reference frames and superselection rules and follows the [30 milestones](learning/MILESTONES.md) into the new proofs. The [LLM reading guide](llms.txt) maps questions to the authoritative files.

## Reproduce the checks

With Python 3.10 or later, run from the repository root.

```sh
python3 verification/check_loss_readout.py
python3 verification/verify_tag_masks.py
python3 verification/verify_auxiliary_converse.py
```

The [verification guide](verification/README.md) describes the finite loss-channel and resource comparisons.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
