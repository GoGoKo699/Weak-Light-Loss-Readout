# Learning milestones

Twelve milestones establish the optical and statistical model. The remaining eighteen follow the two-mode limit, the tagged receivers and the sharp auxiliary-photon threshold.

## Background and preliminaries

| ID | Central question | Understanding target and connection | Depends on | Source |
| --- | --- | --- | --- | --- |
| M01 | Where does the relative phase live? | Locate phase in the coherence between two site-occupation states. | — | [Model](../science/model.md) |
| M02 | Why keep vacuum in the source state? | Relate brightness to slot probabilities and the frequency of useful source photons. | M01 | [Review, Sec. IV](https://arxiv.org/html/2505.04765v3#S4) |
| M03 | What does a phase measurement estimate? | Connect the change of a detector distribution to Fisher information per attempted slot. | M01–M02 | [Model](../science/model.md) |
| M04 | How do power transmission and number loss differ? | Relate individual survival to binomial photon loss and distinguish amplitudes from probabilities. | M02 | [Model](../science/model.md) |
| M05 | Which amplitudes can still interfere after loss? | Trace out the environment and identify why the two histories must share an environment record. | M01, M04 | [Model](../science/model.md) |
| M06 | What can a station measure without a local optical phase standard? | Average over independent local phase rotations and identify the coherences retained inside fixed total-number sectors. | M01, M05 | [Reference-frame bridge, §§II.B–II.C and III.C](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) and [model](../science/model.md) |
| M07 | Why do adjacent reference occupations matter? | Balance the local charge change between a photon at A and a photon at B. | M05–M06 | [Two-mode limit](../science/two_mode_limit.md) |
| M08 | How can local records reveal a nonlocal phase? | Compute the slope of an output parity measurement in a two-branch block at quadrature. | M03, M07 | [Two-mode limit](../science/two_mode_limit.md) |
| M09 | What is counted as a shared resource? | Track initial photons, transmitted modes and shared entanglement through preparation and loss. | M04, M06 | [Reference-frame bridge, §§IV.A.1 and VI.D](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) and [model](../science/model.md) |
| M10 | What constrains a local effect's off-diagonal entry? | Use the partial transpose to turn the coherence entry into a two-by-two positivity bound. | M06, M08 | [Review, Sec. VI.1](https://arxiv.org/html/2505.04765v3#S6.SS1) and [Tsang](https://arxiv.org/abs/1108.1829) |
| M11 | How can an event have a phase slope and little usable information? | Compare the probability denominators for a vacuum-contaminated event and a vacuum-free event. | M02–M03, M10 | [Bridge](README.md) |
| M12 | Which information must a photon herald leave hidden? | Explain why an occupancy record may reveal that a photon arrived while preserving uncertainty about the station. | M07–M11 | [Review, Sec. VI.5](https://arxiv.org/html/2505.04765v3#S6.SS5) |

## Argument and results

| ID | Central question | Understanding target and connection | Depends on | Source |
| --- | --- | --- | --- | --- |
| M13 | Where does the vacuum competitor come from? | Compare a signal branch with a history that lost one fewer reference photon at the signal station. | M04–M07 | [Two-mode limit](../science/two_mode_limit.md) |
| M14 | How much does each competing vacuum history weigh? | Use adjacent binomial weights to connect branch probability and vacuum mass. | M13 | [Two-mode limit](../science/two_mode_limit.md) |
| M15 | Why weight the two loss directions? | Use the fractions of lost photons on each side to bound a coherent sum by two diagonal sums. | M10, M14 | [Two-mode limit](../science/two_mode_limit.md) |
| M16 | How does the bound stay uniform in photon number? | Average the inverse loss count against its binomial law and recover an absolute bound at fixed transmission. | M04, M15 | [Two-mode limit](../science/two_mode_limit.md) |
| M17 | What singles out complete reference survival? | Explain why a total count of one more than the initial reference is a vacuum-free event. | M07, M13 | [Two-mode limit](../science/two_mode_limit.md) |
| M18 | Where does the harmonic mean enter? | Evaluate information from a two-branch block at quadrature and sum over the charge sectors. | M08, M17 | [Two-mode limit](../science/two_mode_limit.md) |
| M19 | How is the exact benchmark obtained? | Multiply by survival, optimize over all reference occupations and use uniformity to allow photon-count mixtures. | M09, M16, M18 | [Two-mode limit](../science/two_mode_limit.md) |
| M20 | Why is there an optimal finite photon count? | Balance reference coherence against survival and use the path spectrum to bound the high-count tail. | M18–M19 | [High transmission](../science/high_transmission.md) |
| M21 | How does this tradeoff change near perfect transmission? | Connect adjacent amplitude gradients to a Dirichlet energy, then minimize the resulting bias in photon count. | M20 | [High transmission](../science/high_transmission.md) |
| M22 | How can a tag be added without adding a shared ebit? | Write parity copying as a local isometry and track the unchanged Schmidt coefficients. | M09, M12 | [Tagged receiver](../science/tagged_receiver.md) |
| M23 | What information does a local pair label retain? | Trace two matched histories to the same pair label when the signal changes sides. | M07, M12, M22 | [Tagged receiver](../science/tagged_receiver.md) |
| M24 | Why does parity identify an occupied source slot? | Add the two local labels and check vacuum and one-photon inputs for every bulk loss count. | M05, M23 | [Tagged receiver](../science/tagged_receiver.md) |
| M25 | How much information survives in each accepted block? | Condition the binomial reference on surviving bulk count and evaluate the local quadrature information. | M18, M24 | [Tagged receiver](../science/tagged_receiver.md) |
| M26 | What changes when only one station has a tag? | Learn which loss pattern its bit identifies and which total-count records stay free of vacuum. | M17, M23–M24 | [One tag](../science/one_tag.md) |
| M27 | What has to be implemented locally? | Translate the parity copy and quadrature into number-preserving gates and assess the fixed-pulse alternative. | M08, M23, M25 | [Implementation](../science/implementation.md) |
| M28 | How can a herald lose information? | Evaluate vacuum dilution, then trace out the erased legs of a four-photon repetition tag and identify the which-arm record they can carry. | M05, M11, M24, M27 | [Implementation](../science/implementation.md) and [reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) |
| M29 | What do all sixteen erasure masks contribute? | Compare two independent Bell pairs with the tag that connects every opposite-arm pair of photons. Include the no-bulk-loss fallback when no tag pair is usable. | M19, M25–M28 | [Auxiliary threshold](../science/auxiliary-threshold.md) and [verification](../verification/README.md) |
| M30 | How many auxiliary photons preserve the sharp Fisher deficit? | Balance the probability of erasing an arm's entire tag against the bulk deficit. Follow the local vacuum-support argument that forces the logarithmic coefficient even with coherent launch allocations. | M09, M13, M19, M28–M29 | [Auxiliary threshold](../science/auxiliary-threshold.md) |
