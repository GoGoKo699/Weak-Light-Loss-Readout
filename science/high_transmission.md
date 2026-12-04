# Optimal reference size at high transmission

The [two-mode limit](two_mode_limit.md) reduces the optimized weak-source figure of merit to $`C_\star(\eta)=\max_{N\ge0}\eta^N h_N`$. The lossless deficit of $`h_N`$ has leading order $`\pi^2/N^2`$. At high transmission the optimal $`N`$ balances this finite-size deficit against the no-loss penalty $`1-\eta^N`$.

Write $`x=-\log\eta`$. For any integer maximizer $`N_\star(\eta)`$,

```math
N_\star(\eta)\sim\left(\frac{2\pi^2}{x}\right)^{1/3},
\qquad
1-C_\star(\eta)\sim 3\left(\frac{\pi}{2}\right)^{2/3}x^{2/3}
\qquad(x\downarrow0).
```

The limit first extracts the leading Fisher coefficient at fixed $`\eta`$, then takes $`\eta\to1`$.

## The lossless optimal coefficient

With $`f_k=\sqrt{p_k}`$, let $`G_N(p)`$ be the harmonic-mean objective. Its exact deficit is

```math
1-G_N(p)=\frac{f_0^2+f_N^2}{2}
+\sum_{k=0}^{N-1}(f_{k+1}-f_k)^2\alpha(f_k,f_{k+1}),
\qquad
\alpha(a,b)=1-\frac{(a-b)^2}{2(a^2+b^2)}.
```

This follows by subtracting the harmonic mean from the arithmetic mean at each adjacent pair and accounting for the two endpoint weights. Define $`\alpha(0,0)=1`$. For nonnegative arguments $`1/2\le\alpha\le1`$. Take the trial vector proportional to $`\sin(\pi k/N)`$ for $`N\ge2`$. It vanishes at the endpoints and has discrete gradient energy $`2[1-\cos(\pi/N)]`$ after normalization. This yields $`\limsup_{N\to\infty}N^2(1-h_N)\le\pi^2`$.

For the lower bound choose a minimizing vector for the deficit at each $`N`$. The upper estimate and $`\alpha\ge1/2`$ imply

```math
f_0^2+f_N^2=O(N^{-2}),\qquad
\sum_{k=0}^{N-1}(f_{k+1}-f_k)^2=O(N^{-2}).
```

Interpolate linearly with $`u_N(k/N)=\sqrt{N}f_k`$. Its squared gradient norm is $`N^2\sum_k(f_{k+1}-f_k)^2`$. Its squared norm is $`1-(f_0^2+f_N^2)/2-\sum_k(f_{k+1}-f_k)^2/6`$, which tends to one. The endpoint values tend to zero. The uniform gradient bound gives equicontinuity by Cauchy–Schwarz. Thus along a subsequence attaining the lower limit, $`u_N`$ converges uniformly and weakly in $`H^1([0,1])`$ to a nonnegative $`u\in H_0^1([0,1])`$ of unit norm.

On each compact interval contained in $`\{u>0\}`$, the interpolant is uniformly bounded away from zero for large $`N`$. Its cell increments tend uniformly to zero by the gradient bound. Hence $`\alpha(f_k,f_{k+1})\to1`$ uniformly on cells meeting that interval. Weak lower semicontinuity gives a lower bound by the interval's integral of $`|u'|^2`$. Exhaust the open positive set by finite unions of such intervals. An almost-everywhere differentiability point with $`u=0`$ is a minimum and has zero derivative, so $`\int_{\{u>0\}}|u'|^2=\int_0^1|u'|^2`$. Applying the Dirichlet Poincaré inequality gives

```math
\liminf_{N\to\infty} N^2(1-h_N)\ \ge\
\int_0^1 |u'|^2\ \ge\ \pi^2\int_0^1 |u|^2=\pi^2.
```

This argument justifies the continuum limit for arbitrary maximizing number profiles. The lossless leading constant and the sine trial state also appear in the continuum analysis of [Zhang and Jennewein](https://arxiv.org/html/2501.16670v3).

## Optimizing the photon count

Choosing an integer $`N`$ near $`(2\pi^2/x)^{1/3}`$ yields $`1-e^{-xN}h_N=O(x^{2/3})`$. Consequently every maximizing $`N_\star`$ tends to infinity, as $`h_N<1`$ at every fixed $`N`$. At the maximizer, $`1-e^{-xN_\star}`$ and $`1-h_{N_\star}`$ each lie below the combined deficit. The no-loss estimate bounds $`N_\star`$ above by a constant times $`x^{-1/3}`$. The proved lossless deficit bounds it below by a positive constant times $`x^{-1/3}`$. In this range

```math
1-e^{-xN}h_N=xN+\frac{\pi^2}{N^2}+o(x^{2/3}).
```

The error is uniform when $`N x^{1/3}`$ stays in a compact subinterval of $`(0,\infty)`$. After dividing by $`x^{2/3}`$, the limit is the function $`y+\pi^2/y^2`$ of $`y=N x^{1/3}`$. Its unique minimizer is $`(2\pi^2)^{1/3}`$, with minimum $`3(\pi/2)^{2/3}`$. Integer rounding changes $`y`$ by at most $`x^{1/3}`$ and leaves both leading results intact.
