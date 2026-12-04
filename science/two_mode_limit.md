# Exact limit with one reference mode per station

Let $`F_N^\star(\epsilon,\eta)`$ optimize the all-trial phase Fisher information over references of total initial photon number $`N`$ and local number-invariant receivers under the [model](model.md). Set $`h_0=0`$ and define

```math
h_N=\max_{p\in\Delta_N}\sum_{k=0}^{N-1}\frac{2p_kp_{k+1}}{p_k+p_{k+1}},
\qquad
\Delta_N=\{p_k\ge0:\ \sum_{k=0}^Np_k=1\}.
```

Use zero for a summand with zero denominator. Then for every $`N`$

```math
\epsilon\eta^N h_N\ \le\ F_N^\star(\epsilon,\eta)\ \le\
\epsilon\eta^N h_N+\frac{2\epsilon^2}{\eta(1-\epsilon)}.
```

The upper bound applies to PPT measurements. In particular the exact optimized leading coefficient for arbitrary initial photon count is $`C_\star(\eta)=\max_{N\ge0}\eta^N h_N`$, where the remainder bound is uniform in $`N`$. [Zhang and Jennewein](https://arxiv.org/html/2501.16670v3) derive the underlying lossless harmonic-mean objective for the number-invariant quantum Fisher information. We use a local measurement to attain this objective in the no-loss record, then bound the accessible information in every loss-contaminated record.

## The four vectors in a local count sector

Write the local basis as $`|s,b\rangle`$, with signal occupation $`s`$ and surviving reference occupation $`b`$. Consider a total-count sector $`q=(q_A,q_B)`$ with both $`q_A,q_B\ge1`$. The vacuum and both one-signal alternatives fit in this sector. There is a fourth vector in the joint Hilbert space with one signal photon at each station.

```math
\begin{aligned}
w &=|0,q_A\rangle_A|0,q_B\rangle_B,&
u &=|1,q_A-1\rangle_A|0,q_B\rangle_B,\\
v &=|0,q_A\rangle_A|1,q_B-1\rangle_B,&
z &=|1,q_A-1\rangle_A|1,q_B-1\rangle_B.
\end{aligned}
```

Sectors with zero at either station have no one-signal coherence, so they contribute zero phase information. The state in any other sector has the unnormalized matrix

```math
(1-\epsilon)V_q|w\rangle\langle w|+
\frac{\epsilon}{2}\left(D_{u,q}|u\rangle\langle u|+D_{v,q}|v\rangle\langle v|
+e^{-i\phi}C_q|u\rangle\langle v|+e^{i\phi}C_q^*|v\rangle\langle u|\right).
```

Here $`V_q`$ is the vacuum branch reference probability, $`D_{u,q},D_{v,q}`$ are the reference probabilities for the respective signal locations, and $`C_q`$ is the reference coherence joining them. The phase appears only in the off-diagonal pair. Number-sector probabilities are independent of $`\phi`$.

## The no-loss sectors attain the harmonic mean

The count $`q_A+q_B=N+1`$ implies a signal photon and zero reference losses. For a reference input density matrix $`R`$ in the basis $`|k,N-k\rangle`$, write $`p_k=R_{kk}`$. The entries in this sector are

```math
D_{u,q}=\eta^N p_{q_A-1},\qquad
D_{v,q}=\eta^N p_{q_A},\qquad
C_q=\eta^N R_{q_A-1,q_A}.
```

The two-dimensional block has quantum Fisher information $`2\epsilon |C_q|^2/(D_{u,q}+D_{v,q})`$, including its trace. To see this, normalize the block by its phase-independent probability $`\epsilon(D_{u,q}+D_{v,q})/2`$. The derivative of the resulting qubit's Bloch vector is orthogonal to the vector and has magnitude $`2|C_q|/(D_{u,q}+D_{v,q})`$. Its squared magnitude is the quantum Fisher information of the normalized block. Positivity gives $`|R_{k,k+1}|^2\le p_kp_{k+1}`$ and the pure reference $`\sum_k\sqrt{p_k}|k,N-k\rangle`$ attains all these bounds.

Each station can read the quadrature of its local pair $`\{|0,q_i\rangle,|1,q_i-1\rangle\}`$ and communicate the binary outcome. Choose the relative quadrature so that $`e^{-i\phi}C_q`$ is read at its zero crossing at the nominal phase. Each of the four sign records has probability $`\epsilon(D_{u,q}+D_{v,q})/8`$ there and derivative of magnitude $`\epsilon |C_q|/4`$. This attains the sector quantum Fisher information with local effects. Choose the maximizing $`p`$ and combine every other sector into a phase-independent flag to obtain $`F=\epsilon\eta^N h_N`$.

## Vacuum overlap bounds every lossy sector

For a PPT effect $`E`$ in sector $`q`$, $`E_{uv}`$ becomes the matrix entry between $`z`$ and $`w`$ under partial transpose at B. The corresponding positive principal minor gives $`|E_{uv}|^2\le E_{ww}E_{zz}`$. The record probability is at least $`(1-\epsilon)V_q E_{ww}`$ and its derivative has magnitude at most $`\epsilon |C_q E_{uv}|`$. Summing over effects uses $`\sum_y(E_y)_{zz}=1`$ and yields

```math
F_q\le \frac{\epsilon^2}{1-\epsilon}\frac{|C_q|^2}{V_q}
```

whenever $`V_q>0`$. When $`E_{ww}=0`$, the derivative vanishes by the same minor bound. If a measurement has a singular probability at the nominal phase, the bound also holds by taking the limit from phases with nonzero probability. The argument uses the measurement inequality underlying [Tsang's weak-light bound](https://arxiv.org/abs/1108.1829). The reference can be entangled across the stations, so it remains to bound the vacuum weight in the sector of each coherence.

Let $`L=N+1-q_A-q_B\ge1`$ be the number lost on the one-signal branch. A term in $`C_q`$ comes from a common loss vector $`\ell=(\ell_A,\ell_B)`$ with $`\ell_A+\ell_B=L`$. Its absolute magnitude is at most $`\sqrt{d_u(\ell)d_v(\ell)}`$, the geometric mean of the two diagonal weights for this loss vector. This follows from positivity of the input reference density matrix and the product pure-loss amplitudes. The sums over loss vectors of the diagonal weights are $`D_{u,q}`$ and $`D_{v,q}`$.

Take the input reference used by the $`u`$ alternative and lose one fewer photon at A when $`\ell_A>0`$. This is a vacuum branch term in $`V_q`$. If $`r_A=q_A-1+\ell_A`$ was the initial occupation at A, the probability ratio is

```math
\frac{B_\eta(r_A,\ell_A-1)}{B_\eta(r_A,\ell_A)}
= \frac{\eta}{1-\eta}\frac{\ell_A}{q_A}.
```

Each vacuum contribution has a unique preimage with $`\ell_A>0`$. Therefore $`\sum_\ell \ell_A d_u(\ell)=(1-\eta)q_A V_q/\eta`$. Starting from the $`v`$ reference and losing one fewer photon at B yields $`\sum_\ell \ell_B d_v(\ell)=(1-\eta)q_B V_q/\eta`$.

Write $`t_A=\ell_A/L`$ and $`t_B=\ell_B/L`$. For a given loss vector the weighted sums $`t_A d_u+t_B d_v`$ and $`t_B d_u+t_A d_v`$ have product at least $`d_ud_v`$, since the excess is $`t_At_B(d_u-d_v)^2`$. Applying Cauchy–Schwarz to the sum of the square roots of their products and using the shift identities gives

```math
|C_q|^2\le \frac{(1-\eta)(q_A+q_B)}{\eta L}V_q
\sum_\ell\bigl[t_Bd_u(\ell)+t_Ad_v(\ell)\bigr].
```

This also proves that $`V_q=0`$ forces $`C_q=0`$ in a lossy sector. Sum the weighted diagonals on the right over all count sectors at fixed $`L`$. Equal pure loss makes the total loss binomial, $`J\sim\operatorname{Bin}(N,1-\eta)`$, independently of the initial split $`(k,N-k)`$. Conditional on $`J=L`$ and split $`(k,N-k)`$, the expected fractions of losses at A and B are $`k/N`$ and $`(N-k)/N`$, because each subset of $`L`$ lost photons is equally likely. The $`u`$ term contributes the B fraction and the $`v`$ term the A fraction, giving total weighted mass $`\Pr(J=L)`$ after including the zero-coherence sectors. Restricting to $`q_A,q_B\ge1`$ can only decrease this sum. Since $`q_A+q_B=N+1-L`$, the total lossy-sector bound is

```math
\frac{\epsilon^2(1-\eta)}{\eta(1-\epsilon)}
\mathbb{E}\left[\frac{N+1-J}{J}\mathbf{1}_{\{J>0\}}\right].
```

Use $`N+1-J\le N+1`$ and the binomial identity

```math
\mathbb{E}\frac{\mathbf{1}_{\{J>0\}}}{J}
\le 2\mathbb{E}\frac{1}{J+1}
\le \frac{2}{(N+1)(1-\eta)}
```

to obtain the uniform total loss-sector contribution of at most $`2\epsilon^2/[\eta(1-\epsilon)]`$. The vacuum state $`N=0`$ has no reference coherence and has zero information in this model.

## Varying the prepared number

Before the loss channel, dephase the reference in its total occupation. This leaves all allowed outcome probabilities invariant. Indeed, each common loss vector removes the same total from the ket and bra, while the source density matrix has equal total occupation on its ket and bra. Different initial reference totals therefore give different combined output totals and disappear under the local number projection. This argument also holds for unbounded support by approximating with finite number cutoffs in trace norm.

With the input dephased, outcome statistics are a phase-independent mixture of the fixed-$`N`$ protocols. Revealing the mixture label can only increase information, so total Fisher information is at most the corresponding average of the known-$`N`$ bounds. By uniformity the same remainder also holds when the prepared number distribution depends on $`\epsilon`$. Optimizing over $`N`$ is sufficient for the leading term, and a finite maximizer exists for fixed $`\eta<1`$ because $`0\le h_N\le1`$. The [five-photon comparison](tagged_receiver.md#five-photon-comparison) evaluates this optimum at two transmissivities.
