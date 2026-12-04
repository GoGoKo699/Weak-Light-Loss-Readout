# A four-photon receiver with a tag at one station

A single tag at station A is enough to recover phase information from the event that exactly one bulk photon was lost at A. At $`\eta=7/8`$, a three-photon bulk reference and this tag beat the optimized [one-reference-mode limit](two_mode_limit.md) by $`3.23\%`$ in the weak-signal coefficient. The [two-tag receiver](tagged_receiver.md) keeps additional loss records and gives a larger coefficient in the five-photon example.

## Identify a loss without resolving the signal location

Prepare $`\sum_{k=0}^n\sqrt{p_k}|k,n-k\rangle`$ in the two bulk modes. At A, use the same local parity-copy isometry as in the two-tag receiver to put one tag photon in dual-rail state $`|k\bmod 2\rangle`$. The reference delivered to station B consists of its bulk mode. This local encoding keeps the Schmidt coefficients $`\{\sqrt{p_k}\}`$ across the station split. The [loss channel](model.md#signal-and-lossy-reference) acts independently on both bulk modes and both tag rails with power transmissivity $`\eta`$.

Use an erasure record when the tag is lost. When the tag arrives, each station resolves its combined surviving bulk and signal occupation $`q_i`$, excluding the tag count. Let $`s_A\in\{0,1\}`$ denote the local signal occupation in a basis component, and let $`t_A=k\bmod 2`$ be its tag bit. At A also resolve the pair label $`r_A=t_A\oplus s_A`$. Each fixed $`(q_A,r_A)`$ block at A contains the pair

```math
|0,q_A,r_A\rangle_A,
\qquad |1,q_A-1,1-r_A\rangle_A,
```

where the slots are signal occupation, surviving bulk occupation and tag bit. At B the corresponding pair is $`|0,q_B\rangle_B,|1,q_B-1\rangle_B`$. A block missing one of its vectors has zero phase information. The relations $`q_A=k-\ell_A+s_A`$ and $`r_A=t_A\oplus s_A`$ imply

```math
r_A\oplus(q_A\bmod 2)=\ell_A\bmod 2.
```

These labels agree for both alternatives that produce a relative-phase term, because the alternatives share the same loss vector and have the same $`q_i`$. The station measurements therefore preserve the coherence within the readout pair. For surviving tags, use local quadrature on either of these disjoint sets of records.

| Recorded condition | One signal photon | Vacuum signal |
| --- | --- | --- |
| $`q_A+q_B=n+1`$ | No bulk loss | Impossible |
| $`q_A+q_B=n`$ and $`r_A\oplus(q_A\bmod 2)=1`$ | One bulk loss at A | Impossible because vacuum at this count has no bulk loss |

The tag counts and pair labels have phase-independent probabilities, so the protocol can combine every remaining case into a flag with zero phase information. Tag survival contributes the factor $`\eta`$ in the all-trial information. The quadratures act inside local number sectors and use a fixed nominal phase as in the [two-tag receiver](tagged_receiver.md).

## Score the retained phase information per incident trial

Write $`H(p)=\sum_{k=0}^{n-1}2p_kp_{k+1}/(p_k+p_{k+1})`$, with a zero contribution for a zero denominator. Conditional on tag survival, the no-bulk-loss record contributes $`\epsilon\eta^n H(p)`$. In the record with one bulk photon lost at A, reference amplitudes become $`\sqrt{k p_k(1-\eta)\eta^{n-1}}`$ in the basis $`|k-1,n-k\rangle`$. The loss environment is fixed to this loss vector, so it preserves the adjacent coherence in these amplitudes. The local quadratures in each retained pair give the same harmonic-mean expression for these unnormalized weights. Both contributions and the tag survival factor give

```math
F_{\mathrm{one\ tag}}=\epsilon C_{\mathrm{one\ tag}},\qquad
C_{\mathrm{one\ tag}}=\eta^{n+1}H(p)
+(1-\eta)\eta^n\sum_{k=1}^{n-1}
\frac{2k(k+1)p_kp_{k+1}}{k p_k+(k+1)p_{k+1}}.
```

For $`n=3`$, take $`p=(3,5,5,3)/16`$. Then $`H(p)=25/32`$ and the weighted harmonic sum is $`115/114`$. At $`\eta=7/8`$ this yields

```math
C_{\mathrm{one\ tag}}=\frac{4052545}{7471104}\approx0.54242920,
\qquad
C_\star=(7/8)^2(12-8\sqrt{2})\approx0.52544193.
```

The resource is four prepared reference photons in four optical reference modes, three of those modes at A and one at B. The signal adds one optical mode at each station. The comparison permits all initial photon counts in the two-mode baseline. It uses ideal local number-invariant operations and the specified loss model. At finite brightness, combining the exact receiver score with the [uniform remainder bound](two_mode_limit.md) also certifies a strict advantage when $`\epsilon<\eta\Delta/(2+\eta\Delta)`$, where $`\Delta=C_{\mathrm{one\ tag}}-C_\star`$. This interval extends to approximately $`0.00738`$ in the example.
