# Polarization selects the shortest experiment

A bath qubit starts independently in $`\rho=(I+r\cdot\sigma)/2`$. Keep the [record and intervention model](extension.md). The conditional bath motions for probe values zero and one are $`V(t)=e^{-ibt f\cdot\sigma}`$ and $`U(t)=e^{-iat e\cdot\sigma}`$ on unit axes. We choose one grid of positive durations. A successful classical explanation must match **every** program on that grid by one law of probe channels chosen before the trial. The controller may keep arbitrary reference systems and outcome records.

## Classification

For nonparallel axes and positive speeds the shortest distinguishing grid is as follows.

| Initial bath | Unequal speeds | Equal speeds |
| --- | ---: | ---: |
| Maximally mixed | 3 | 4 |
| Nonzero polarization perpendicular to the axis sum | 2 | 3 |
| Polarization with a component along the axis sum | 2 | 2 |

Speeds here refer to $`a,b`$ or equivalently to the Bloch speeds $`2a,2b`$. If a speed is zero or the axes are collinear, diagonalize both generators together. The bath label never changes. Initial off-diagonal terms drop out upon tracing the bath, so sampling the initial diagonal suffices for every length. One interval always admits the reduced probe channel. The first row is proved in the [maximally mixed analysis](extension.md).

## A test and converse for any two durations

Write $`W_0=V(t_1), W_1=U(t_1)`$ and diagonalize the relative final motion

```math
V(t_2)^\dagger U(t_2)=\sum_z z P_z.
```

The following two probability distributions must agree for a simulation, and their agreement suffices.

```math
p_i(z)=\mathrm{Tr}(P_z W_i\rho W_i^\dagger),\qquad i=0,1.
```

For necessity, send a computational input, discard it fully, and prepare plus in the last interval. The final transverse coherence is proportional to $`\sum_z z p_i(z)`$ or its conjugate. The two possible eigenvalues, when distinct, identify the distribution from this mean. No preselected channel sequence can transmit the discarded bit past the reset. A scalar relative unitary gives only one eigenvalue.

For sufficiency set $`G_{ij}(z)=\mathrm{Tr}(P_z W_i\rho W_j^\dagger)`$. Each matrix is positive by the Hilbert–Schmidt Gram identity. Expand the first joint state into computational probe blocks. For the final bath trace resolve the projectors in the frame rotated by $`V(t_2)`$. On each z contribution the first step multiplies the probe blocks by $`G_{ij}(z)`$, the intermediate instrument acts normally, and the final gate is $`\mathrm{diag}(1,z)`$. This follows because the final bath unitary on value one contributes z at the trace, and the instrument acts on the probe and its reference only. It holds for each Kraus branch separately.

With equal probabilities the diagonal entries are both $`p(z)`$. Zero weight gives a zero matrix. Otherwise $`G_{10}(z)/p(z)`$ lies in the closed unit disk. Draw a unit phase w with that mean, using the two opposite phases along its diameter. Draw z first with weight $`p(z)`$. Averaging the first gate $`\mathrm{diag}(1,w)`$ and the corresponding final gate now realizes precisely the block expansion, including the branch probabilities.

## Which differences can the final interval see?

Write $`R_e(t),R_f(t)`$ for rotations by $`2at,2bt`$ and $`D(t)=R_e(t)-R_f(t)`$. Pauli multiplication gives the vector part of $`V^\dagger U`$ in the convention scalar times identity minus i times a Pauli vector,

```math
n(t)=\sin(at)\cos(bt)e-\cos(at)\sin(bt)f+\sin(at)\sin(bt)e\times f.
```

The two probabilities agree exactly when $`n(t_2)\cdot D(t_1)r=0`$, including the degenerate case. Divide the vector by $`\sin(at)\sin(bt)`$ near zero. The coefficients become $`\cot(bt),-\cot(at),1`$. At unequal speeds these functions are independent. Comparing the reciprocal and linear terms of $`\cot u=1/u-u/3+O(u^3)`$ forces both cotangent coefficients to vanish. Thus the analysis vectors span three dimensions. At equal speeds their span is exactly the plane perpendicular to $`e+f`$.

No nonzero r can satisfy $`D(t)r=0`$ for all t. Put $`u=ae,v=bf`$. The first derivative at zero would require $`r=c(u-v)`$. The second derivative then equals

```math
4c\,[u\times(u\times(u-v))-v\times(v\times(u-v))]
=-4c(u-v)\times(u\times v).
```

Nonparallel axes force $`c=0`$. This already finishes the unequal-speed case.

## A hidden direction that needs one more interval

At equal speeds the half-turn J about $`e+f`$ exchanges e and f, hence $`J D(t) J=-D(t)`$. The difference sends the axis into the perpendicular plane and sends the plane into the axis. For any nonzero axial component some duration therefore produces a visible plane component, regardless of the original plane component.

For a nonzero r entirely in the plane, every two-duration choice has the simulation above. Choose a first duration giving a nonzero axial difference. Discard the probe, input one in both experiments and let the bath rotate by $`R_e(t_2)`$. For small positive duration the axial difference acquires a plane component because $`e\times(e+f)\ne0`$. Discard again and send plus for a duration whose analysis direction detects that component. A suitable transverse measurement distinguishes the two final states. The preselected null cannot retain the first bit through the resets.

The existence of a grid leaves resonant grids untouched. For example a final interval with scalar relative unitary has no resolving power in the two-step test. No claim is made for a noise source allowed to observe the input. For the distinction from common fields across several schedules see the [comparison of classical models](../references/RELATED_WORK.md) and the [three-interval analysis](three.md).

Run `python3 verification/check_polarization.py` with NumPy to [compare the classification with direct matrix experiments](../verification/check_polarization.py).
