# Model and figure of merit

## Signal and lossy reference

Station A and station B each receive one signal mode per independent slot. For $`0<\epsilon<1`$, the state of their signal modes is

```math
\rho_\phi=(1-\epsilon)|00\rangle\langle00|
+\epsilon|\psi_\phi\rangle\langle\psi_\phi|,
\qquad
|\psi_\phi\rangle=\frac{|10\rangle+e^{i\phi}|01\rangle}{\sqrt{2}}.
```

The parameter $`\phi`$ is the relative phase and $`\epsilon`$ is the probability of a signal photon. Its presence is unheralded. The vacuum-plus-one-photon model is exact throughout the proofs. Joint measurements across independent signal slots and higher signal occupations are outside the model.

A reference prepared independently of the signal has internal phase coherence between its optical modes. Each reference mode undergoes independent pure loss with the same power transmissivity $`0<\eta<1`$. The loss environment starts in vacuum and its outputs are inaccessible. Our convention for one mode is

```math
|r\rangle\longmapsto\sum_{\ell=0}^r \sqrt{B_\eta(r,\ell)}\,|r-\ell\rangle\,|\ell\rangle_E,
\qquad
B_\eta(r,\ell)=\binom r\ell\eta^{r-\ell}(1-\eta)^\ell .
```

All loss probabilities are charged after reference preparation. The baseline supplies one reference mode per station in each slot. The symmetric tagged construction supplies one bulk mode and two tag rails per station. It uses three bulk photons and one tag photon per station in the five-photon example. The one-tag variant adds two tag rails at station A and uses four reference photons. The optical reference is the sole correlated quantum system delivered to the stations. Receiver work ancillas start locally, uncorrelated with the delivered optical state. The stations may coordinate by shared classical randomness and may know the prepared total photon count. The measurement symmetry excludes an independent optical phase reference.

## Receiver and scoring

The stations act locally after receiving their modes and may exchange classical records. Their measurement effects commute with both local total photon numbers, each including the station's signal and reference modes. This is the measurement restriction imposed by independent optical phase rotations at the two stations. Ideal number-invariant control can resolve the relevant totals coherently within each sector. A permitted local measurement may rotate states within a fixed total sector before measuring. The model allows general number-invariant operations, including operations beyond passive linear optics. Detector and control imperfections are absent from the ideal model.

Writing $`Q_A,Q_B`$ for the local photon-number operators, local phase averaging has the equivalent projection

```math
\mathcal{T}(X)=\sum_{q_A,q_B} P_{q_A,q_B}X P_{q_A,q_B},
\qquad P_{q_A,q_B}=P^{(A)}_{q_A}\otimes P^{(B)}_{q_B}.
```

Allowed effects depend only on $`\mathcal{T}(X)`$. They may be refined by first recording both totals. That refinement preserves positivity under partial transpose at station B, denoted PPT, and can only increase classical Fisher information. The baseline upper bound therefore applies to the full class of locally number-invariant PPT measurements, which contains the allowed local protocols. Local number-invariant measurements attain its leading coefficient.

For a record $`y`$ with probability $`p_y(\phi)`$, the all-trial Fisher information at a nominal phase $`\phi_0`$ is

```math
F(\phi_0)=\left.\sum_y\frac{(\partial_\phi p_y(\phi))^2}{p_y(\phi)}\right|_{\phi_0}.
```

For a continuous record, use the corresponding density integral. Probabilities include each incident trial. We keep a failure record when a protocol bypasses readout. A phase-independent failure adds zero information and reduces the probability available to the informative records. The constructive bounds use local quadrature at a chosen nominal phase. They give local phase sensitivity and do not constitute a global phase-estimation protocol.

The leading coefficient is $`\lim_{\epsilon\to0}F(\phi_0)/\epsilon`$ for fixed $`\eta`$. The [two-mode bound](two_mode_limit.md) controls the remainder uniformly in the prepared reference photon count. The [high-transmission analysis](high_transmission.md) takes $`\eta\to1`$ after the leading coefficient is determined.
