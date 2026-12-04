# Sharp auxiliary photon threshold

Fix $`0<\eta<1`$ and write $`q=1-\eta`$. A slot contains vacuum with probability $`1-\epsilon`$ or the independent signal $`(|10\rangle+e^{i\phi}|01\rangle)/\sqrt2`$ with probability $`\epsilon`$. The reference launches exactly $`N`$ photons, split into exactly $`R`$ auxiliary and $`n=N-R`$ bulk photons. There is one bulk mode per arm and every reference mode undergoes the same independent pure loss. The stations use local number-invariant operations and classical communication. Their input includes no signal herald. The local Fisher information $`F`$ counts every slot. Take the weak-light limit for each finite optical architecture, allowing optimization of the state and receiver at that mode count. Define $`h=\limsup_{\epsilon\downarrow0}F/\epsilon`$.

**Theorem.** In the logarithmic regime $`R=O(\log N)`$, attaining the known-single-signal deficit $`1-h=q/(\eta N)+o(N^{-1})`$ is possible exactly when $`Nq^{R/2}\to0`$. Equivalently, the sharp logarithmic coefficient is $`2/\log(1/q)`$ with a diverging additive margin:

~~~math
R-\frac{2\log N}{\log(1/q)}\longrightarrow+\infty.
~~~

The converse permits bulk–auxiliary entanglement and coherent variation of the auxiliary arm counts. The construction charges optical photons and uses a growing number of auxiliary rails. It uses ideal local controls.

## Herald from any surviving opposite-arm pair

Take $`m_A=\lfloor R/2\rfloor`$ and $`m_B=\lceil R/2\rceil`$ designated one-photon legs. One A photon uses $`2^{m_B}`$ orthogonal rails to encode $`m_B`$ logical qubits. Each B photon encodes $`m_A`$ qubits in the same way. Put one Bell pair $`\Phi^+=(|00\rangle+|11\rangle)/\sqrt2`$ on every edge of the complete bipartite graph. Each photon stores the endpoint qubits of all edges incident on it. The state is the equal superposition of the edge-bit assignments in this rail basis. It is prepared independently of the bulk.

Read the local total of each set of rails nondestructively. Uniform loss acts on an occupied leg as identity with probability $`\eta`$ and as erasure otherwise. The mask is independent of the signal. Given surviving legs on both arms, select their edge. Its Bell factor is pure after all erased legs and other factors are ignored. The stations each apply a local signal-occupation-controlled $`Z`$ to their selected endpoint and measure it in the $`X`$ basis. Vacuum leaves $`\Phi^+`$ and gives even parity. A signal at either arm gives exactly $`\Phi^-`$ and odd parity. Each individual tag outcome has the same amplitude for the two signal locations. The transcript has zero vacuum leakage and preserves the relative phase. The controlled gates are number invariant.

After this herald, use the local bulk quadrature for a known signal. Its sharp shaped-state deficit is $`q/(\eta n)+o(n^{-1})`$, established in the [phase-reference sister repository](https://github.com/GoGoKo699/Loss-Limited-Quantum-Phase-Reference/blob/main/science/asymptotics.md). The tag fails with probability $`q^{m_A}+q^{m_B}-q^R`$. Thus $`Nq^{R/2}\to0`$ gives the heralded coefficient with respect to $`N`$. On a failed tag mask the receiver can still use the ordinary no-bulk-loss record. Independent Bell pairs instead require the larger coefficient $`2/\log[1/(1-\eta^2)]`$ for the same bulk target. Their missing-edge probability is $`(1-\eta^2)^{\lfloor R/2\rfloor}`$, and incomplete pairs alone supply separable tags.

## All 16 finite erasure masks

Take $`N=7`$, $`R=4`$, $`\eta=7/8`$, and the same bulk profile $`(1,3,3,1)/8`$ in both designs. The independent edges are A₁B₁ and A₂B₂. Each correlated leg uses four rails. A row with $`k`$ survivors has probability $`7^k/4096`$. A “no” entry uses the vacuum-free no-bulk-loss fallback.

| Surviving legs | Independent Bell herald | Correlated herald |
|---|---|---|
| None | No | No |
| A₁ | No | No |
| A₂ | No | No |
| B₁ | No | No |
| B₂ | No | No |
| A₁ A₂ | No | No |
| B₁ B₂ | No | No |
| A₁ B₁ | Yes | Yes |
| A₁ B₂ | No | Yes |
| A₂ B₁ | No | Yes |
| A₂ B₂ | Yes | Yes |
| A₁ A₂ B₁ | Yes | Yes |
| A₁ A₂ B₂ | Yes | Yes |
| A₁ B₁ B₂ | Yes | Yes |
| A₂ B₁ B₂ | Yes | Yes |
| A₁ A₂ B₁ B₂ | Yes | Yes |

Herald availability is $`3871/4096`$ for the independent design and $`3969/4096`$ for the correlated design. If $`M\sim\mathrm{Bin}(3,7/8)`$ bulk photons survive, the conditional harmonic-mean score is $`M/(M+1)`$. This gives $`H=1463/2048`$ on herald-capable masks and $`H_0=\eta^3(3/4)=1029/2048`$ on other masks. At quadrature the chosen receiver scores exactly

~~~math
F_{\rm independent}=\epsilon\frac{2947399}{4194304},
\qquad F_{\rm correlated}=\epsilon\frac{2968665}{4194304}.
~~~

These are achieved scores at the stated common profile. Each chosen herald or fallback branch is vacuum-free. Failure records have their full trial probabilities and carry zero information in this receiver. The no-edge masks of both designs leave a separable auxiliary state independent of the bulk, so the one-mode bound makes the fallback leading-optimal at this profile. On an edge mask the tag counts are fixed and the signal-conditional number sectors are those of the bulk.

For a single dual-rail qubit per leg, a four-qubit W state also gives a partial crossed-mask herald. Any two survivors have state $`(|\Psi^+\rangle\langle\Psi^+|+|00\rangle\langle00|)/2`$. Signal-controlled local rail swaps followed by the joint rail record $`11`$ accept a signal with probability $`1/4`$ on that mask, with zero vacuum leakage and the same amplitude for either signal location. Four-qubit GHZ repetition has a separable reduced state after any erasure. Its classical tag correlations leave the one-mode weak-light limitation in force.

## Converse via vacuum support

Write $`u,v`$ for the two signal-location vectors, including reference amplitudes but excluding the signal's factor $`1/\sqrt2`$. Each is indexed by a common full Fock loss record, local total charge sector $`(x,y)`$, and a pure preparation label if the input is mixed. Set $`P=\|u\|^2,\ Q=\|v\|^2`$, each summing to one. The letters $`u,v`$ refer to signal at A and B, respectively. The local charge blocks follow from invariance. Refine each separable measurement effect into rank-one products in its charge block. This can only increase information. To contribute at leading order an effect must have zero vacuum probability, hence zero vacuum amplitude for all the underlying loss and pure preparation labels. Let $`\langle a_0|,\langle b_0|`$ be the two signal-zero components of a product bra.

Call a label deep if at least $`R+1`$ bulk photons were lost at each arm. Fix B's loss record and a deep signal-at-A label. If $`L_A`$ is the total loss at A, the A launch charge is $`j=x-1+L_A\ge x+R`$. Expand the launched reference at that charge in A auxiliary Fock allocations $`\nu`$ and corresponding bulk occupation $`k=j-|\nu|`$. Write $`b_\nu`$ for its conditional B vector after the fixed B loss and charge projection, and $`g_\nu=\langle b_0|b_\nu\rangle`$.

For each $`\nu`$, consider a vacuum loss record that erases exactly $`\nu`$ auxiliary photons at A and $`k-x\ge0`$ A bulk photons, with the same B loss record. The vacuum outcome amplitude must vanish. Only launch terms $`\nu'\ge\nu`$ componentwise contribute. The term $`\nu'=\nu`$ is a positive pure-loss amplitude times $`g_\nu`$ times the overlap of $`a_0`$ with $`|x,0_{\rm aux}\rangle`$. All other terms have $`|\nu'|>|\nu|`$. If this local overlap is nonzero, descending in $`|\nu|`$ forces every $`g_\nu=0`$. It follows that the whole signal-at-A outcome amplitude vanishes. The reflected argument works for signal at B. Consequently, in a deep label a vacuum-free product outcome with a phase response must have zero overlap with the local signal-zero, auxiliary-vacuum rail at each arm.

For a deep label project $`u`$ onto B auxiliary nonvacuum and $`v`$ onto A auxiliary nonvacuum. For shallow labels keep both vectors. Let $`P',Q'`$ be the new squared norms, and set $`\delta=\tfrac12\sum(P+Q-P'-Q')`$. This projection is a mathematical bound. It does not assume that a local auxiliary vacancy can be flagged in the original coherent state. Informative dark effects are unchanged by the projection. The one-branch outcome amplitudes yield zero information in their respective labels. Convexity applied to the signal-only statistics over labels, then the two-rail quantum Fisher bound on each projected block, gives

~~~math
h\le\sum\frac{2P'Q'}{P'+Q'},
\qquad
1-h\ge\delta+\frac12\sum\frac{(P'-Q')^2}{P'+Q'} .
~~~

A useful limiting detail is that for a fixed receiver the dark-outcome reduction follows by domination by its known-signal Fisher density. In a fixed finite architecture it also applies to a sequence of receivers optimized at each brightness. Approximate an outcome score by finite coarse grainings and refine their effects into products. For any finite list of normalized product effects, optimize their positive weights subject to completeness, a linear problem with at most $`D^2`$ real constraints in support dimension $`D`$. A basic solution uses at most $`D^2`$ effects. Take a compact subsequence of weights and product rays, with convergent pure decompositions for a varying input state. Bound per-label Fisher information by splitting the vacuum weight evenly among the finitely many signal labels and applying Cauchy–Schwarz. Positive limiting vacuum weight makes $`F/\epsilon`$ vanish for that record. The continuous tangent bound $`4|\langle ab|(\partial_\phi-i\mu)\psi\rangle|^2`$ for each pure signal block holds for every real gauge $`\mu`$. At a dark limit ray with one branch zero, choose the gauge that gives zero at that ray. For the other dark rays use the block-optimal gauge and the same tangent on the projected block. Completeness bounds their summed tangents by its quantum Fisher information. This also handles singular nominal-phase probabilities.

## The vacancy deficit adds to the bulk loss deficit

Put $`r_A=x,r_B=y-1`$ and use total loss labels $`L_A,L_B`$. The score $`X=q(r_A-r_B)-\eta(L_A-L_B)`$ has mean difference $`2q`$ under $`P,Q`$. Its physical, unshifted form is a sum of $`N`$ signed centered Bernoulli variables conditional on each launch allocation. Its variance is $`\eta qN`$ and its fourth moment is $`O(N^2)`$ uniformly in the allocation. These count probabilities depend only on Fock diagonals, also for coherent inputs.

Suppose $`1-h=O(N^{-1})`$. Then $`\delta=O(N^{-1})`$. Center $`X`$ at the midpoint of its two means. The deleted mass changes its mean difference by at most $`O(\sqrt N\,\delta^{3/4})=o(1)`$ by Hölder's inequality. The sum of its retained second moments is at most $`2\eta qN+O(1)`$. Weighted Cauchy–Schwarz in the projected discrimination term gives

~~~math
1-h\ge\delta+\frac{q}{\eta N}+o(N^{-1}).
~~~

For a lower bound on $`\delta`$, let $`J`$ be the actual launch total at A. Use the label $`j=x+L_A`$, equal to $`J`$ under $`Q`$ and $`J+1`$ under $`P`$. The arm score $`(q r_A-\eta L_A)\mathbf1_{j\le K+1}`$, for $`K=\lfloor N^{1/3}\rfloor`$, has mean difference $`q\Pr(J\le K)`$ and summed second moments $`O(K+1)`$. The physical score conditional on $`J`$ is centered with variance $`\eta qJ`$. Apply weighted Cauchy–Schwarz to the unprojected $`P,Q`$ and their Fisher deficit bound to obtain $`\Pr(J\le K)=O(\sqrt{K/N})`$. The other arm has the same bound.

Thus with probability $`1-o(1)`$ both bulk launch counts exceed $`K-R`$. Conditional on each such Fock allocation both bulk losses exceed $`R`$ with probability $`1-o(1)`$ uniformly, independently of auxiliary loss. With $`a`$ auxiliary photons launched to A, the two auxiliary vacancy probabilities are $`q^a`$ and $`q^{R-a}`$. Their average is at least $`q^{R/2}`$ pointwise. These are precisely the vacancies deleted by the two projectors on deep labels, so $`\delta\ge(1-o(1))q^{R/2}`$. Attaining the known leading coefficient requires $`\delta=o(N^{-1})`$ and forces the threshold.

## Scope and precedents

The finite construction uses four rails per correlated photon and two per independent Bell photon. The independent photons can be embedded in the same four rails with two unused levels. The asymptotic construction uses $`m_A2^{m_B}+m_B2^{m_A}`$ auxiliary rails. The weak-light limit precedes the large-$`N`$ limit. The theorem covers any fixed finite mode count at each $`N`$ and does not address a joint limit of unbounded mode count as brightness vanishes at fixed $`N`$.

The [two-mode limit](two_mode_limit.md) supplies the unheralded baseline and fallback. The [phase-reference converse](https://github.com/GoGoKo699/Loss-Limited-Quantum-Phase-Reference/blob/main/science/converse.md) supplies the single-signal loss-score comparison. Stas et al. demonstrated nonlocal nondestructive photon-presence heralding using networked matter qubits and pre-generated entanglement. Here the optical tags are counted at launch and suffer the same transmission loss as the bulk. [Stas et al., Nature 651, 326–332 (2026)](https://doi.org/10.1038/s41586-026-10171-w).

Run the [mask verifier](../verification/verify_tag_masks.py) for exact enumeration, parity amplitudes and all-slot Fisher scores.
