# From a nonzero coefficient to a shot budget

[Return experiment](witness.md) · [Classical approximation](approximation.md)

The theorem guarantees a signal for some pulse. The following experiment works without knowing the appropriate probe axis. It also gives a scale for a timing choice if norm and commutator bounds are available. There is no finite trial budget uniform over all nonclassical Hamiltonians.

## Randomizing the outer settings

Use the [notation of the proof](witness.md). Use independent Haar unitaries $`V,Q`$ on the probe in each trial. Take $`M=V\,\mathrm{diag}(1,-1,0,\ldots,0)V^\dagger`$ and prepare $`(I\pm M)/s`$. Use the same $`M`$ at readout and keep the two outer pulses paired. Write $`\overline W`$ for the mean over both settings and the middle pulse. Every run returns one signed value in $`[-1,1]`$.

Let $`\|Y\|_2^2=\tau_d(Y^\dagger Y)`$ on the bath, and use the analogous normalized convention on the probe. Put $`m^2=\tau_s(M^2)=2/s`$, $`N=s^2-1`$. For the two regimes define $`k`$ and $`C`$ by

| Condition | k | Bath matrices |
| --- | --- | --- |
| Some couplings fail to commute | 2 | $`C_{ji}=-[B_j,B_i]`$ |
| All couplings commute but some drift commutator survives | 3 | $`C_{ji}=i[B_j,[A,B_i]]`$ |

A computable lower bound on the magnitude of the leading coefficient is

```math
\gamma_0=\frac{2s^2 m^2}{N^2}\sum_{ij}\|C_{ji}\|_2^2 .
```

In the second row this is exact. In either case it is strictly positive by the [separation argument](witness.md).

### Derivation

The conjugation matrices on the traceless basis are real orthogonal. Haar invariance and irreducibility give zero first moments and entry covariances $`\mathbb E[R_{ab}R_{cd}]=\delta_{ac}\delta_{bd}/N`$. For instance averaging a rank-one matrix under this representation gives a scalar identity with the same trace. Likewise the coordinate vector of $`M`$ has second moment $`m^2 I_N/N`$.

Completing the basis by the identity gives $`\sum_i S_i Y S_i=s\,\mathrm{Tr}(Y)I-Y`$ and $`\sum_i S_i^2=N I`$. These follow by expanding the same basis-independent sum in normalized matrix units with an adjoint on the right. Expanding the squared commutators gives

```math
\sum_\ell \langle [S_i,S_\ell],[S_j,S_\ell]\rangle
=2s^2\delta_{ij}.
```

First averaging the rotation in $`T_C`$ contracts the two output indices and pairs the input commutators with factor $`1/N`$. Averaging $`M`$ and using this last identity gives $`\mathbb E\|T_C\|_2^2=\gamma_0`$.

For $`k=2`$ the additional terms $`G(M)/2`$ and $`G(RM)/2`$ in the proof contribute nonnegative squares. Their cross term vanishes after averaging $`R`$, as does the cross term of $`G(M)`$ with $`T_C`$. Pairing $`G(RM)`$ with $`T_C`$ gives zero because $`\tau_s(M[S_i,M])=0`$. Thus $`\gamma=\mathbb E\|F_k\|_2^2\ge\gamma_0`$.

The continuous average can be replaced for this purpose by matching the first two moments of the real coordinates of $`R`$ and $`M`$ independently. Such finite mixtures exist by the convex hull theorem in finite dimensions. The design cost of implementing a sampled unitary is separate from the number of trials.

## Controlled expansion

Let $`h=\min_c\|H-cI\|_\infty`$ over real scalars. On the joint normalized Hilbert–Schmidt space, the commutator generator has norm at most $`2h`$. Each of the four propagators is an isometry, and rotations and the central projection are contractions. The product rule bounds the absolute derivative of order $`j`$ of the score by $`(8h)^j`$ for every real time, since $`m^2\le 1`$. Average and use evenness to obtain

```math
\left|\overline W(t)-(-1)^k\gamma t^{2k}\right|
\le \frac{(8h|t|)^{2k+2}}{(2k+2)!}.
```

In particular the magnitude is at least $`g=\gamma_0 t^{2k}/2`$ if

```math
0\lt t^2\le\frac{\gamma_0(2k+2)!}{2(8h)^{2k+2}} .
```

This conservative sufficient range can be small. With no quantitative promise the randomization still yields a nonzero analytic mean for sufficiently small positive times, without specifying a usable number of shots.

### No universal shot count

Consider $`H_\delta=\cos\delta\,I\otimes Z+\sin\delta\, Z\otimes X`$. For small positive angles it has a noncommuting bath drift. At zero angle it is a bath-only Hamiltonian. Since $`H_\delta^2=I`$, the two propagators differ by at most $`\|H_\delta-H_0\|_\infty=O(\delta)`$ at every time, even if the experimenter knows the angle. Telescoping four intervals bounds the trace distance per run by four times this norm. A hybrid argument over trials multiplies the bound by at most the number of runs, including classical adaptation between runs. Any fixed trial budget therefore fails at sufficiently small angles.

## Decision rule and imperfections

For $`n`$ independent trials let $`\widehat W`$ be their signed mean. Suppose the absolute systematic shift is bounded by $`e_0`$ under the null and $`e_1`$ under the alternative. Reject the null when

```math
|\widehat W|\gt e_0+\sqrt{2\ln(2/\alpha)/n}.
```

Hoeffding's inequality for values in an interval of length two bounds false alarms by $`\alpha`$. For a true ideal magnitude at least $`g\gt e_0+e_1`$, a miss requires a one-sided deviation in the direction opposite the signal. The miss probability is at most $`\beta`$ if

```math
n\ge \frac{2(\sqrt{\ln(2/\alpha)}+\sqrt{\ln(1/\beta)})^2}
{(g-e_0-e_1)^2}.
```

For ideal operations and fixed confidence this sufficient cost scales as $`t^{-8}`$ or $`t^{-12}`$ at fixed Hamiltonian. It is a guarantee for this estimator. A mean separation alone does not prove a minimax trial lower bound.

Replacing ideal steps by channels within half diamond distance $`\delta_j`$ changes a bounded mean by at most $`2\sum_j\delta_j`$ by telescoping and trace-norm contractivity. Include preparation and readout as channels when appropriate. Under the Hamiltonian alternative, interval errors $`\Delta t_i`$ add at most $`2h\sum_i|\Delta t_i|`$ by integrating the centered generator. These bounds also allow averages of per-run errors.

Under the classical null, a jittered history independent of the sign and central pulse still cancels, conditional on the outer settings. A setting-dependent middle-pulse delay can instead change the sampled history. A bound on the target Hamiltonian alone gives no bound on an unrestricted classical field in this situation. Match the timing or supply an independent null calibration. At vanishing contrast any fixed uncontrolled bias can dominate the test.
