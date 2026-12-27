# Why a sixth-order signal is unavoidable

[Model](model.md) · [Contrast proof](witness.md) · [Finite-shot implications](sensitivity.md)

Suppose all the $`B_i`$ commute, but $`[A,B_i]\ne 0`$ for some coupling. A more ingenious choice of pulses might appear to reveal the bath at a lower power of time. A classical approximation rules this out.

Fix the Hamiltonian and define $`D(t)`$ as follows. On the four-interval grid of step $`t`$, choose a classical common cause, take the supremum of the final trace distance $`\|\rho_{\rm out}-\sigma_{\rm out}\|_1/2`$ from the target over all input states and pulse programs, then take the infimum over classical choices. As $`t\downarrow0`$,

```math
D(t)=\Theta_H(t^6).
```

The lower bound follows from the nonzero sixth-order score. If a model's worst trace distance is $`\epsilon`$, each mean of a contraction differs by at most $`2\epsilon`$. Taking the signed average preserves this bound while the classical score is zero. Below we construct a single classical process for the upper bound. The proof works for any fixed number of unitary pulses and bounds the error by the sixth power of total duration. It concerns single-run separation, with no assertion about an optimal statistical exponent.

## A random Hamiltonian

In the interaction picture of the bath drift, set $`B_i(u)=e^{iuA}B_i e^{-iuA}`$. The final bath rotation drops out of the partial trace. Choose a common eigenbasis of the initial couplings and draw one label $`\lambda`$ uniformly. Define

```math
\begin{aligned}
a_i(u)&=\langle\lambda|B_i(u)|\lambda\rangle,\\
v_i(u)&=(I-|\lambda\rangle\langle\lambda|)B_i(u)|\lambda\rangle,\\
b_i(u)&=a_i(u)+\xi\cdot v_i(u).
\end{aligned}
```

The dot product is real, using real and imaginary coordinates of the bath vector. The $`2d`$ entries of $`\xi`$ are independent uniform signs, drawn once per trajectory. Evolve the probe with $`\sum_i S_i b_i(u)`$ between pulses. This samples an ordinary random unitary history independently of the program. Sharing the same signs across all indices and times is essential.

## Compare ordered products

Let $`T`$ be the total duration. Expand the time-ordered density-operator evolution in commutators, keeping pulses exact. A term of degree $`q`$ in the interaction has $`q`$ time integrals over an ordered simplex. On expanding each commutator into left and right multiplication, tracing the mixed bath gives a normalized trace of an ordered product of $`q`$ bath operators. By cyclicity the initial identity disappears. The corresponding classical factor is the mean product of the $`b_i`$. The system factors are identical term by term.

It suffices to match all scalar products through total degree five, counting each integral as one degree and each power of an insertion time as one more. The product order can be arbitrary.

**One and two insertions.** The first moments match exactly. The conditional mean product of two factors is $`a_i a_j+\mathrm{Re}\langle v_i,v_j\rangle`$, with their respective time arguments. This equals the real part of the diagonal matrix element of the two-operator product. Uniform averaging over labels gives the exact normalized trace because the trace of two Hermitian factors is real.

**Three insertions.** Split each factor into diagonal and off-diagonal parts in the chosen basis. The diagonal product agrees exactly. A product with one off-diagonal part has zero trace. Each off-diagonal part starts at order one in time. Thus through order two in the insertion times, only pairs of first-order off-diagonal parts remain. Move the untouched diagonal factor to the front by cyclicity. For each pair of distinct labels $`\mu,\lambda`$, the first-order column entries are

```math
i u A_{\mu\lambda}
\big(a_i(0)-a_i^{(\mu)}(0)\big),
```

where the superscript replaces the sampled label by $`\mu`$. They have a common complex phase up to real signs. Their pairwise conjugate products are real, so the diagonal matrix element is exactly the conditional covariance used by the classical signs at this order. The third centered moment of the signs vanishes. The error in a three-factor product is therefore $`O_H(T^3)`$.

**Four and five insertions.** At four insertions we need only constant and linear terms. A single off-diagonal factor or a single centered random variable contributes zero. At five insertions the constant is the joint eigenvalue moment. The respective errors are $`O_H(T^2)`$ and $`O_H(T)`$.

## Uniform remainder

For each of the finitely many words through degree five the Taylor remainders above are uniform on $`[0,T]`$ for bounded $`T`$. Probe factors are bounded by products of operator norms, since conjugating a factor by pulses preserves its norm. The simplex contributes $`T^q/q!`$. For the tail let $`K`$ bound the operator norms of the quantum interaction and all sampled classical Hamiltonians, uniformly in time. Such a bound exists by finite dimension, unitary conjugation and finite sign support. Each commutator has induced trace norm at most $`2K`$. Each evolution therefore has a tail bounded in trace norm by

```math
\sum_{q\ge 6}(2KT)^q/q!
\le e^{2KT}(2KT)^6/6! .
```

All constants are independent of the pulse angles and input. Together these estimates give the required upper bound at $`T=4t`$. In particular the [spin example](spin.md) has a genuine short-time obstruction even though its peak at a later time is maximal.
