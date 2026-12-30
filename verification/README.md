# Numerical checks for the four-interval test

Run the script from this directory with Python 3, NumPy and SciPy.

```sh
python3 check.py
python3 moments.py
```

The main script uses a fixed seed and prints the package versions, the peak contrast, maximum errors and a table of short-time coefficients. It reads no data and creates no output files. A failed check raises an exception and exits with nonzero status. The numerical examples test the formulas and their conventions. The universal statements require the mathematical argument.

## Direct simulation

The system is the first tensor factor. For system dimension $`s`$ and bath dimension $`d`$, the two initial states are $`(I_s\pm M)/s\otimes I_d/d`$. The observable $`M`$ is a traceless Hermitian contraction. Each run uses four identical free propagators $`U_t=\exp(-itH)`$ with pulses $`Q,P,Q^\dagger`$ in chronological order. The script averages half the difference between the two final expectations of $`M`$ over the central pulses $`P`$. It uses the four Pauli operators for qubits and the shift and phase operators and all their products in higher dimensions.

For $`H=aI\otimes X+bZ\otimes Z`$, $`M=X`$ and $`Q=\exp(-i\pi X/4)`$, the comparison formula is

```math
W=-64a^2b^4\cos^2(rt)\left(\frac{\sin(rt)}{r}\right)^6,
\qquad r=\sqrt{a^2+b^2}.
```

The script uses the continuous limit at $`r=0`$. It checks $`W=-1`$ at $`(a,b,t)=(1,\sqrt{2},\pi/(3\sqrt{3}))`$, tests vanishing coefficients and time, and samples 48 signed parameter triples. Replacing both outer pulses by the identity gives zero contrast for each triple.

Two additional controls test the null model.

- Each of twelve classical trajectories contains four independently generated completely positive trace-preserving maps. Within a trajectory the same maps are used for every pulse and both inputs. The construction uses random isometries and allows nonunital maps.
- A bath-controlled Hamiltonian has the form $`\sum_j H_j\otimes |v_j\rangle\langle v_j|`$. The script chooses a random bath basis and independent system Hamiltonians. It checks both the contrast and the bath transfer for three dimension pairs and three durations.

## Three dephasing intervals

For each $`d\in\{2,3,5\}`$, the script draws three independent pairs of bath unitaries $`(V_j,U_j)`$. Direct simulation uses the block diagonal matrices with blocks $`V_j,U_j`$. The phase construction first changes the bath frame. Set $`L_0=I`$, $`L_j=V_jL_{j-1}`$ and $`W_j=L_{j-1}^\dagger V_j^\dagger U_j L_{j-1}`$.

Take eigenvectors $`p_i,r_k`$ of $`W_1,W_3`$, respectively. The matching eigenvalues give the first and last phases. Write $`x=\langle r_k|p_i\rangle`$ and $`y=\langle r_k|W_2|p_i\rangle`$. Each endpoint pair of positive mass gets two equally weighted middle phases with the prescribed conditional mean

```math
p_{ik}=\frac{|x|^2+|y|^2}{2d},
\qquad
\mathbb E[z_2\mid i,k]=\frac{\overline{x}y}{d p_{ik}}.
```

The phase gates are $`\mathrm{diag}(1,z_j)`$. The same law is used across all pulse pairs and inputs. For each dimension the script checks normalization, positivity, unit moduli and equality of the reduced outputs on the four Pauli basis operators. The ten pulse conjugations in each gap have verified rank ten. They span the qubit unitary channels because these channels act as the identity on the scalar sector and by a real three-dimensional rotation on the traceless sector. Bilinearity therefore covers all unitary pulse pairs for each sampled triple of bath interactions.

## Transfer and short-time coefficient

Let $`K_t=U_t(Q\otimes I_d)U_t`$. The normalized transfer and the projected contrast are

```math
F(t)=\frac{1}{s}\mathrm{Tr}_S\big[K_t(M\otimes I_d)K_t^\dagger\big],
\qquad W(t)=\frac{1}{d}\mathrm{Tr}\big[F(-t)F(t)\big].
```

The negative argument arises from propagating the terminal observable backwards. Every physical run uses the same duration in all four intervals.

For $`(s,d)\in\{(2,2),(3,2),(4,3)\}`$ the script compares direct propagation with this identity at two durations. It computes Taylor coefficients independently using iterated commutators with $`H`$. The generic examples first transfer at order $`k=2`$. The examples with one interaction term and a noncommuting bath Hamiltonian first transfer at order $`k=3`$. If $`F_k`$ denotes the coefficient of $`t^k`$, the tested leading term is

```math
W(t)=(-1)^k\frac{\mathrm{Tr}(F_k^\dagger F_k)}{d}t^{2k}
       +O(t^{2k+2}).
```

Exact identities use an absolute tolerance of $`5\times10^{-12}`$. For the short-time check the script evaluates the projected contrast to avoid subtracting two close readouts. Its ratio to the predicted leading term must lie within 1% of unity at $`t=0.004`$. Combining this ratio with the value at twice that duration cancels the quadratic correction. The extrapolated ratio must agree with unity to $`2\times10^{-5}`$.

## Reference run

With NumPy 2.3.5 and SciPy 1.17.0, the peak was $`-1.000000000000`$. The maximum errors for the closed form, three-interval simulation and projection identity were all below $`2\times10^{-15}`$. The leading signs were positive for all three fourth-order examples and negative for all three sixth-order examples. Rounding may vary across platforms. A successful run ends with `All numerical checks passed.`

## Shared randomness in the classical approximation

The second script uses NumPy to check the [ordered products](../science/approximation.md) for two diagonal couplings on a three-level bath with a complex Hermitian drift. It enumerates three initial labels and all 64 real sign vectors. The degree of a word counts one per insertion plus the powers of the insertion times. All 242 ordered words through degree five agree to within 5 × 10⁻¹². The reference run gave a maximum difference of 2.22 × 10⁻¹⁶. Using independent signs for each coupling loses cross-correlations and fails at degree four. The additional 486 words at degree six include mismatches even with shared signs. A word mismatch alone gives no operational lower bound. That bound comes from the measured contrast.

## When can a measurement record save one interval?

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.

## [Polarization selects the shortest experiment](../science/polarization.md)

Run `python3 verification/check_polarization.py` from the repository root with Python 3.11 and numpy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.
