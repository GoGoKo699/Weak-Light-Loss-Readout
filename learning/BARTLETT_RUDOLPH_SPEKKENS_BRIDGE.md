# Reference-frame symmetry and weak-light readout

Read Bartlett, Rudolph, and Spekkens, *Reference frames, superselection rules, and quantum information*, alongside the optical source and detector model. Section references below follow the authors' preprint. [Rev. Mod. Phys. 79, 555 (2007)](https://doi.org/10.1103/RevModPhys.79.555)

| Read in the review | Use in this project |
| --- | --- |
| §§II.B–II.C, phase averaging and symmetry | Average independently over the two local optical phases. A matrix element survives when its bra and ket have the same total photon number at each station. [§II.B](https://arxiv.org/pdf/quant-ph/0610030v3#page=4) · [§II.C](https://arxiv.org/pdf/quant-ph/0610030v3#page=6) |
| §III.C, entanglement under local number constraints | A delocalized photon alone has coherence between different local-number sectors. Supplying a second delocalized photon can put the two alternatives into the same local-number sector. [§III.C](https://arxiv.org/pdf/quant-ph/0610030v3#page=15) |
| §IV.A.1, a quantum phase reference | Include the reference in the state and ask which phases can be measured in the signal and reference jointly. [§IV.A.1](https://arxiv.org/pdf/quant-ph/0610030v3#page=21) |
| §VI.D, resources of a bounded shared reference | Track shared entanglement and the ability to act as a phase reference as separate properties. The bulk reference supplies the local-number coherence. A Bell tag encoded in fixed local photon-number sectors supplies an occupancy test. [§VI.D](https://arxiv.org/pdf/quant-ph/0610030v3#page=49) |

For the application to astronomical weak light, Huang et al. explain the signal model and the need to preserve spatial coherence when recording occupancy. [§IV](https://arxiv.org/html/2505.04765v3#S4) · [§VI.5](https://arxiv.org/html/2505.04765v3#S6.SS5)

## A supplied photon and an unheralded slot

Use a single reference photon in $`(|10\rangle+|01\rangle)/\sqrt{2}`$. Conditional on a signal photon and reference survival, the combined local count $`(1,1)`$ occurs with probability $`1/2`$. Its two histories differ in which station receives the signal photon. Local rotations within the one-photon sectors and the parity of the readouts give unit conditional phase Fisher information at quadrature.

For a vacuum-plus-one-photon source, the same count also certifies an occupied slot because two detected photons exceed the launched reference count. With signal probability $`\epsilon`$ and reference transmission $`\eta`$, the information per slot is $`\epsilon\eta/2`$. Once the reference has several photons, lossy counts can agree with a vacuum history and the same argument gives no occupancy certificate. [Two-mode proof](../science/two_mode_limit.md)

## Bell parity preserves the arrival alternatives

Write the two tag states as $`|\Phi_\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt{2}`$, with each logical qubit encoded in the rails of one photon. Conditional on a local signal photon, a station applies $`Z`$ to its tag qubit. Acting at either station maps $`|\Phi_+\rangle`$ to the same state $`|\Phi_-\rangle`$. Local $`X`$ measurements give equal signs on vacuum and opposite signs for a signal photon. The individual sign distribution is identical for the two signal alternatives, and both alternatives leave the same tag state. [Auxiliary threshold](../science/auxiliary-threshold.md)

For four tag photons, label the arms $`A_1,A_2`$ and $`B_1,B_2`$. Two independent Bell tags pair equal indices. If only $`A_1`$ and $`B_2`$ survive, those photons each carry one half of a different erased Bell pair. Giving each photon two logical qubits in four rails lets the source put a Bell pair on every opposite-arm connection. The same two survivors now carry a whole Bell pair. Repeat for $`A_2,B_1`$ to obtain the two additional masks. Each has probability $`\eta^2(1-\eta)^2`$. [Exact mask checks](../verification/README.md)

Check the environment as well as the detected parity. In the four-photon repetition state $`(|0000\rangle+|1111\rangle)/\sqrt{2}`$, applying a signal-controlled rail flip can make the two surviving opposite-arm bits disagree. For an odd readout, signal at A and signal at B call for different initial repetition bits. Erased photons retain those bits in orthogonal environment states, destroying the phase term. Compare the four-qubit W tag, whose accepted opposite-arm result instead uses the same erased rail record for both alternatives. [Exact mask checks](../verification/README.md)

## Why the logarithm appears

With $`R`$ auxiliary photons split as evenly as possible and a Bell pair on every opposite-arm connection, the occupancy test works whenever both arms receive an auxiliary photon. The missing-arm probability is of order $`(1-\eta)^{R/2}`$. For the auxiliary loss to be smaller than the bulk reference's $`1/N`$ deficit, solve $`N(1-\eta)^{R/2}\to0`$. The threshold proof also derives the lower bound for an arbitrary state with exactly $`R`$ auxiliary photons. Its vacuum histories remove all auxiliary photons at one station and change the bulk loss so the same local total can be observed. This connects the reference-frame symmetry to the operational restriction on any vacuum-free local outcome. [Auxiliary threshold](../science/auxiliary-threshold.md)
