# Science

We study a two-station interferometer receiving vacuum in most slots and a delocalized signal photon in the remaining slots. Each station also receives part of a reference through a pure-loss channel. A reference photon that disappears can cause the same combined local photon counts as a vacuum-signal event. This coincidence limits the phase information accessible by local measurements.

| Question | Result |
| --- | --- |
| What inputs, trials and receiver operations count? | [Model and Fisher information](model.md) |
| Can a better decoder or more photons remove the ambiguity with one reference mode per station? | [Exact two-mode limit](two_mode_limit.md) |
| Can a reference preserve phase information in records with bulk photon losses? | [Tagged receiver and exact five-photon separation](tagged_receiver.md) |
| How many auxiliary photons restore the single-signal benchmark at fixed loss? | [Sharp threshold and all 16 erasure masks](auxiliary-threshold.md) |
| How much can a single tag recover? | [Four-photon separation with a tag at one station](one_tag.md) |
| How should a two-mode reference grow as transmission approaches one? | [High-transmission law](high_transmission.md) |
| Which local operations implement the receiver and how does leakage affect its information? | [Implementation and imperfections](implementation.md) |

The two-mode limit optimizes over the initial reference and all local number-invariant measurements with classical communication. The upper bound also allows measurement effects with positive partial transpose. The tagged construction changes the reference mode count and uses local number-sector operations. Its Fisher information includes the probability that both tag photons arrive.
