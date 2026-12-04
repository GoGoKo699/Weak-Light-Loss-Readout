# From weak-light interferometry to a loss-tolerant reference

Start with Bartlett, Rudolph, and Spekkens, *Reference frames, superselection rules, and quantum information*, [Rev. Mod. Phys. 79, 555 (2007)](https://doi.org/10.1103/RevModPhys.79.555). The [reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) uses §§II.B–II.C, III.C, IV.A.1 and VI.D to connect local photon-number symmetry to the two receiver tasks. Follow the [30 milestones](MILESTONES.md) from the model through the auxiliary-photon threshold.

For the optical-interferometry setting, read Huang et al., *Quantum-enabled optical large-baseline interferometry: applications, protocols and feasibility*. [arXiv:2505.04765v3](https://arxiv.org/abs/2505.04765v3)

| Read in the review | Carry forward |
| --- | --- |
| [Sec. IV, Model and parameter estimation](https://arxiv.org/html/2505.04765v3#S4) | A weak temporal mode is usually empty. The one-photon part carries the relative optical phase in the probability amplitudes at the two receivers. |
| [Sec. VI.1, Weak-thermal-light nonlocality](https://arxiv.org/html/2505.04765v3#S6.SS1) | A local receiver can suffer a Fisher-information penalty when the large vacuum probability and the weak phase-dependent part contribute to the same outcome. |
| [Sec. VI.2 and VI.5, shared references and occupancy heralding](https://arxiv.org/html/2505.04765v3#S6.SS2) | Shared quantum systems support local detectors with a joint phase-sensitive record. An occupancy record needs to preserve superpositions of the two possible arrival stations. |

The following bridge uses $`\epsilon`$ for the one-photon probability per signal slot and $`\phi`$ for its relative phase. Use $`\eta`$ for **power transmission of each reference link**, $`N`$ for initial reference photons, and $`q_A,q_B`$ for the local counts after the reference passes through the links. For the tagged receiver, count $`q_A,q_B`$ only in the signal and bulk reference. The two rails of each tag carry a separate count.

## First follow the detector record

Consider a single shared reference photon and a single potential source photon. A phase-sensitive record has one combined photon at each station. There are two ways to obtain it. The source photon can be at A and the reference photon at B, or the source can be at B and the reference at A. Each station locally measures a superposition of its signal and reference occupations. The product of the two outcomes depends on the shared phase.

The probability of a phase-sensitive record is $`\epsilon\eta/2`$. A vacuum source cannot give a two-photon record with this one-photon reference. At quadrature the conditional parity has unit Fisher information about $`\phi`$, so the information per attempted slot is $`\epsilon\eta/2`$. Losing the reference leaves a different record and removes its contribution. This is the $`N=1`$ case of the [two-mode theorem](../science/two_mode_limit.md).

With several reference photons, partial survival introduces ambiguity. For instance, a combined count of two can mean that some reference photons survived with the source slot empty. The same count can occur with one fewer surviving reference photon and an occupied signal slot. To apply the local-measurement bound one needs more than this total-count ambiguity. The [proof](../science/two_mode_limit.md) identifies the local product vacuum vector whose weight controls the accessible off-diagonal effect. A phase-sensitive probability derivative of order $`\epsilon`$ contributes information of order $`\epsilon^2`$ when its outcome retains vacuum background. The proof keeps this estimate uniform as the reference photon budget changes.

## Then follow the tags

Before transmission, copy the parity of the initial local bulk count into a one-photon dual-rail tag. At the detector add the local signal occupation modulo two. For example, with three bulk photons and a coherent pair of source histories, take initial local bulk counts $`(1,2)`$ for the history with the source at A and $`(2,1)`$ for the history with the source at B. Both histories give the same pair of parity labels $`(0,0)`$. They can still interfere when the bulk loss history matches.

The sum of the two labels is even for a one-photon source and odd for vacuum in this example. The receiver can therefore identify the occupied-source records without learning the side of arrival. Its interference measurement acts on the two local alternatives left within each label. The [two-tag derivation](../science/tagged_receiver.md) calculates the weighted information across surviving bulk counts. The [one-tag derivation](../science/one_tag.md) shows which losses can be recovered with a tag on only one side.

The phase-slope calculation is local to a chosen quadrature. The [implementation notes](../science/implementation.md) describe which number-preserving gates can produce it and how leakage affects the information. Use the [finite checks](../verification/README.md) after tracing the record by hand.

To approach unit Fisher coefficient at fixed transmission, use the [auxiliary-threshold analysis](../science/auxiliary-threshold.md). It gives the bulk reference's $`1/N`$ loss penalty and the additional probability that the receiver cannot produce an occupancy record.
