# Receiver operations and error tolerance

The [tagged receiver](tagged_receiver.md) can be implemented with number-preserving interactions at each station and photon counting at the end of the slot. Its controls require an ideal cross-Kerr phase and a number-selective exchange. The construction specifies their action on the occupied Fock subspaces.

## Copy and read the tag parity

Each tag starts with one photon in rail $`t_0`$. A balanced rail mixer defines modes $`t_+=(t_0+t_1)/\sqrt2`$ and $`t_-=(t_0-t_1)/\sqrt2`$. Apply the cross-Kerr sign $`\exp(i\pi n_c n_-)`$ between a control mode $`c`$ and the minus rail, then undo the mixer. On the one-photon tag space this is exactly $`X_T^{n_c}`$, where $`X_T`$ exchanges the rail labels. In the mixed basis the plus state is unchanged and the minus state picks up $`(-1)^{n_c}`$. The operation preserves both the control occupation and the total tag occupation.

Use the outgoing bulk mode as the control when preparing the reference. After transmission, use the incoming signal mode as the control at each station. A local pair from the tagged receiver then maps as follows, with the signal, bulk and tag occupations written in that order.

```math
|0,q,t\rangle\longmapsto |0,q,t\rangle,
\qquad
|1,q-1,1-t\rangle\longmapsto |1,q-1,t\rangle.
```

The two alternatives now have the same tag label. Both stations can count their tag rails after the quadrature step. A lost tag produces a zero-count flag and enters the all-trial probability. Neither tag survival nor the charge $`q`$ has to be measured nondestructively before the gates described below.

For this parity-copy operation, a deterministic passive mixer with vacuum auxiliaries cannot realize the controlled rail exchange. Its one-photon action at $`n_c=0`$ must fix each tag rail up to a phase. Passive optics then leaves a photon in that rail when another photon is supplied in $`c`$. The cross-Kerr implementation couples their occupations directly.

## Rotate the signal and bulk modes

Let $`s`$ and $`b`$ be the signal and bulk modes after the tag step. Define $`S_+=|1\rangle_s\langle0|`$ and $`S_-=S_+^\dagger`$. Use a number-selective exchange on the signal's occupations zero and one.

```math
R_\chi=e^{i\chi}S_+ b+e^{-i\chi}b^\dagger S_-,
\qquad
q=n_s+n_b.
```

The operators $`R_\chi`$ and $`q`$ commute. In the pair $`|0,q\rangle,|1,q-1\rangle`$ the exchange has matrix-element magnitude $`\sqrt q`$. A coupling $`g f(q)R_\chi`$ with $`f(0)=0`$ and $`f(q)=q^{-1/2}`$ for $`q>0`$, applied for time $`\pi/(4g)`$, gives the ideal quadrature rotation on every occupied pair. A resolved value of $`q`$ could instead set the pulse time for the plain exchange $`gR_\chi`$. The local settings $`\chi`$ put the two-site parity at quadrature for the operating phase. Final signal and bulk counts record $`q`$ and the binary result. Final tag counts give the pair label and flag tag failure.

## One fixed pulse for the five-photon example

For three bulk photons, a block with phase information has $`1\le q_A,q_B\le 3`$. A linear dependence on charge is sufficient for a strict separation. Use the same pulse duration at both stations and take

```math
h(q)=1+\frac{1/\sqrt3-1}{2}(q-1),
\qquad
u=\sqrt2\,h(2)=\frac{1+1/\sqrt3}{\sqrt2},
\qquad
g\tau=\frac{\pi}{2(1+u)}.
```

Under $`g h(q)R_\chi`$ the Bloch rotation angle is $`\beta_q=2g\tau\sqrt q\,h(q)`$. Since $`\sqrt q\,h(q)`$ equals $`1,u,1`$ at the three informative charges, the deviation from $`\pi/2`$ is at most $`\delta=\pi(u-1)/(2(u+1))=0.085659\ldots`$ radians. Gates at charges with no two-path interference do not enter this bound.

For an informative record $`j`$, let $`D_j`$ be its mass conditional on a signal photon, including tag survival, and let $`C_j`$ be twice the magnitude of its signal coherence. Use the product of the local readout signs. At quadrature its unnormalized mean is $`-D_j\cos\beta_{q_A}\cos\beta_{q_B}`$ because the two alternatives have opposite local signal occupations. Its phase derivative has magnitude $`C_j\sin\beta_{q_A}\sin\beta_{q_B}`$. A binary readout with mass $`D`$ and unnormalized mean $`S`$ has Fisher information $`D(\partial_\phi S)^2/(D^2-S^2)`$. The fixed pulse therefore retains at least $`\cos^4\!\delta`$ of the ideal coefficient. At $`\eta=7/8`$ its per-trial coefficient is at least $`0.53895117`$, above the one-reference-mode-per-station optimum $`0.52544193`$ by at least $`2.57\%`$.

## Vacuum leakage and fringe contrast

Consider the ideal quadrature receiver with phase-independent imperfections. In accepted record $`j`$, let $`r_j`$ be the fraction of the signal mass retained, $`\gamma_j`$ the remaining fringe contrast after retention and $`\lambda_j`$ the probability that a vacuum input is falsely accepted in the record. Take false vacuum acceptance to have equal probability for either parity sign. Write $`\varphi`$ for the phase offset from quadrature. The two unconditional probabilities are

```math
p_{j,\pm}(\varphi)=\tfrac12\bigl[
  \epsilon r_jD_j+(1-\epsilon)\lambda_j
  \pm\epsilon r_j\gamma_j C_j\sin\varphi
\bigr].
```

At $`\varphi=0`$ these records contribute the following Fisher information per slot. Other records may be pooled into a failure outcome.

```math
F_{\rm acc}=\sum_j
\frac{\epsilon^2 r_j^2\gamma_j^2 C_j^2}
     {\epsilon r_jD_j+(1-\epsilon)\lambda_j}.
```

If every informative record has a fixed positive $`\lambda_j`$, this contribution scales as $`O(\epsilon^2)`$ as the source dims. A record with zero false acceptance retains a linear term. To guarantee a linear coefficient for the whole receiver, suppose $`r_j\ge r`$, $`\gamma_j\ge\gamma`$ and $`(1-\epsilon)\lambda_j\le L\epsilon r_jD_j`$ on informative records. Then $`F_{\rm acc}/\epsilon\ge r\gamma^2 C/(1+L)`$, where $`C=\sum_j C_j^2/D_j`$ is the ideal tagged coefficient.

At $`\eta=7/8`$ the separation in the leading coefficient is guaranteed if $`r\gamma^2/(1+L)>0.96071428\ldots`$. With full signal retention, zero leakage permits a common contrast above $`0.98016033\ldots`$. With full retention and perfect contrast, the accepted vacuum-to-signal ratio can be below $`4.08922\%`$. These thresholds describe the stated error model. The control phases, the rates of false vacuum acceptance and the fringe contrast can be measured with blank and calibrated input slots.
