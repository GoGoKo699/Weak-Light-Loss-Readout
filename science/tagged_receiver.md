# A receiver that retains lossy reference events

The receiver uses one bulk reference mode and two tag rails per station. A tag is a single photon in one of two local rails, with computational basis $`|0\rangle_T=|1,0\rangle`$ and $`|1\rangle_T=|0,1\rangle`$. Its rail records the parity of the initial local bulk occupation. The receiver reads a related label that distinguishes the vacuum and one-signal branches without revealing the signal station.

## Reference preparation and local readout

Prepare $`n`$ bulk photons in the balanced binomial state. To each side attach a locally prepared tag in rail zero, then reversibly copy the parity of the local bulk occupation to the tag rail. The reference becomes

```math
|R_n\rangle=\sum_{k=0}^n\sqrt{2^{-n}\binom nk}\,
|k\rangle_A|n-k\rangle_B
|k\bmod 2\rangle_{T_A}|(n-k)\bmod 2\rangle_{T_B}.
```

Before transmission, each tag-copy operation is a local isometry that preserves the corresponding basis vectors' orthogonality. It leaves the Schmidt coefficients across stations equal to those of the bulk state. Both tag photons and all six modes are charged. The preparation uses the bulk state's entanglement and locally initialized tags.

All six modes undergo the reference loss channel. In the receiver, resolve the local tag count and the local combined signal-plus-bulk count $`q_i`$. If either tag is missing, route the whole attempt to a failure record. With one tag photon at each station, an incoming basis vector with source occupation $`s_i`$ and observed tag rail $`r_i`$ has label $`\tau_i=r_i\oplus s_i`$. Use the pair of local vectors

```math
\left\{|0,q_i\rangle|\tau_i\rangle_T,
|1,q_i-1\rangle|1\oplus\tau_i\rangle_T\right\},
```

omitting the second vector when $`q_i=0`$. Resolve the pair label and measure a local quadrature within the pair. This can be expressed as a signal-occupation-controlled rail swap, followed by tag rail readout and a quadrature measurement on the signal and bulk modes within their total-count sector. The rail swap writes $`\tau_i`$ coherently before the tag readout. Combined count and tag count can also be treated as labels of this number-invariant joint measurement. The [implementation analysis](implementation.md) gives more detail on local operations and imperfections.

Now $`\tau_A\oplus\tau_B= (n+s_A+s_B)\bmod2`$ independently of the bulk loss. The vacuum branch yields $`n\bmod2`$ and the one-signal branch yields $`(n+1)\bmod2`$. The appropriate labels therefore separate the branches. For two signal alternatives with the same lost photon counts and same combined count record, the label at each station is $`\tau_i=(q_i+\ell_i)\bmod2`$, where $`\ell_i`$ is the local bulk loss. Both alternatives have the same pair label, so measuring the labels retains their coherence.

## Exact all-trial information

The probability that both tags survive is $`\eta^2`$, independently of their joint rail state. Their conditional channel is identity on the one-photon rail qubits. Let $`M\sim\operatorname{Bin}(n,\eta)`$ be the total surviving bulk count. The same loss transformations as for the untagged bulk state determine the amplitudes of each optical number configuration. To see this, let $`a^\dagger,b^\dagger`$ create a photon in the two bulk modes. Loss sends the occupied symmetric mode $`(a^\dagger+b^\dagger)/\sqrt{2}`$ to the sum of the surviving symmetric mode with amplitude $`\sqrt\eta`$ and the lost symmetric mode with amplitude $`\sqrt{1-\eta}`$. At fixed $`M=m`$, the surviving split has probabilities $`b_{m,x}=2^{-m}\binom mx`$ and the lost split has probabilities $`b_{n-m,\ell_A}`$, independently. The tags associate a rail label to each term according to its initial occupancy $`x+\ell_A`$ at A and the corresponding occupancy at B. They leave these amplitudes unchanged.

In an accepted one-signal block of combined counts $`q_A+q_B=m+1`$, the alternatives use surviving bulk counts $`q_A-1`$ and $`q_A`$ at A. At fixed pair labels the loss-count parity is fixed. Summing over the compatible loss environment multiplies both diagonal amplitudes squared and the off-diagonal coherence by the same loss-pattern probability. The allowed parities exhaust all loss patterns, so they give the same total information for each $`m`$ as the adjacent binomial coherence read in local quadrature. The corresponding contribution per signal photon and successful tag pair is

```math
\sum_{x=0}^{m-1}\frac{2b_{m,x}b_{m,x+1}}{b_{m,x}+b_{m,x+1}}
=\frac{2}{m+1}\sum_{x=0}^{m-1}(m-x)b_{m,x}=\frac{m}{m+1}.
```

The first equality uses $`b_{m,x+1}/b_{m,x}=(m-x)/(x+1)`$. The last uses the binomial mean $`m/2`$, with value zero for $`m=0`$. From the quadrature probability calculation in the [two-mode proof](two_mode_limit.md#the-no-loss-sectors-attain-the-harmonic-mean), the phase information per incident slot at the nominal phase is exactly $`\epsilon T_n(\eta)`$ for this measurement, where

```math
T_n(\eta)=\eta^2\,\mathbb{E}\!\left[\frac{M}{M+1}\right]
=\eta^2-\frac{\eta}{n+1}\bigl[1-(1-\eta)^{n+1}\bigr].
```

The expectation follows from integrating $`(1-\eta+\eta t)^n`$ from zero to one. Vacuum and tag-failure records contribute zero information and keep their full probability in the trial count. This expression is exact throughout the vacuum-plus-one-photon model. It counts phase-bearing events in sectors with one or more bulk photons lost.

## Five-photon comparison

Concavity of $`2xy/(x+y)`$ and reflection symmetry of the path in the [two-mode objective](two_mode_limit.md) allow symmetric maximizing weights for the low-photon cases. At $`N=1`$ the optimum is $`h_1=1/2`$. For $`N=2`$ write the weights as $`(a,1-2a,a)`$. The objective is $`4a(1-2a)/(1-a)`$, with maximum $`h_2=12-8\sqrt{2}`$ at $`a=1-1/\sqrt{2}`$. For $`N=3`$ write the weights as $`(a,1/2-a,1/2-a,a)`$. The objective is $`1/2+3a-8a^2`$, giving $`h_3=25/32`$ at $`a=3/16`$.

For every $`N`$, the harmonic mean is bounded by the geometric mean. Set $`f_k=\sqrt{p_k}`$ to obtain $`h_N\le\max_{\|f\|_2=1}\sum_{k=0}^{N-1} f_k f_{k+1}=\cos[\pi/(N+2)]`$ by the spectrum of the path with $`N+1`$ vertices and off-diagonal entries $`1/2`$. This bounds the value for $`N=4`$, and $`\eta^N h_N\le\eta^5`$ bounds every $`N\ge5`$ at fixed $`\eta<1`$. At both transmissions below, the $`N=2`$ value exceeds these bounds and the exact $`N=0,1,3`$ values. Thus it is the optimum over the entire one-reference-mode-per-station class.

| Power transmissivity | Exact two-mode optimum $`C_\star`$ | Five-photon coefficient $`T_3`$ | Relative increase |
| --- | --- | --- | --- |
| $`4/5`$ | $`\eta^2(12-8\sqrt2)\simeq0.43922656`$ | $`1376/3125=0.44032`$ | 0.25% |
| $`7/8`$ | $`\eta^2(12-8\sqrt2)\simeq0.52544193`$ | $`71687/131072\simeq0.54692841`$ | 4.09% |

The strict inequality also persists at finite source occupancy in the ideal model. Set $`\Delta=T_3(\eta)-C_\star(\eta)>0`$. The uniform remainder in the [two-mode theorem](two_mode_limit.md) guarantees $`\epsilon T_3>\sup_N F_N^\star`$ for

```math
0<\epsilon<\frac{\eta\Delta}{2+\eta\Delta}.
```

At $`\eta=7/8`$ this sufficient upper threshold is approximately 0.00931279. The comparison permits any photon count in the two-mode reference, with the same independent loss, source and ideal controls. The optimal coefficient within the larger multimode class remains open.
