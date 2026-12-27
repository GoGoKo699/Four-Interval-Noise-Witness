# Can an erased input come back?

Imagine two spins. You can rotate and read the first, called the probe. The second is hidden and starts maximally mixed on every trial. Your colleague claims that the probe just sees a fluctuating magnetic field drawn before each trial. They allow any correlations between early and late fluctuations. How could you test the claim?

## First predict a zero

Flip a fair coin and prepare the probe along positive or negative X. Wait, rotate by a quarter turn around X, and wait again. Choose one of the identity, X, Y and Z with equal probability. Wait a third time, undo the quarter turn, wait a fourth time and measure X. Use the same waiting time throughout. Multiply the measurement by the coin sign.

For a fixed field history think of two Bloch vectors just before the random pulse. The difference has components $`(x,y,z)`$. Here is what the middle pulse does to the difference.

| Pulse | First component | Second | Third |
| --- | --- | --- | --- |
| I | x | y | z |
| X | x | −y | −z |
| Y | −x | y | −z |
| Z | −x | −y | z |
| Average | 0 | 0 | 0 |

The remaining rotations are the same for both inputs and for all four middle choices once the history is fixed. The average difference stays zero. Averaging over histories preserves the zero. Using only I and X would leave the first component intact and could falsely indicate a returning signal even in an empty apparatus.

## Now let the hidden spin move

Choose the Hamiltonian $`H=I\otimes X+\sqrt{2}\,Z\otimes Z`$. The hidden spin precesses about a different axis for each probe population. The first quarter turn converts part of the probe's phase information into a population difference. The second interaction transfers information about the sign into the hidden spin. Probe randomization cannot erase that record. The final two intervals convert it back into an X signal.

The [two-spin calculation](../science/spin.md) gives $`W=-64a^2b^4c^2u^6`$ with $`a=1`$, $`b=\sqrt 2`$. Set $`t=\pi/(3\sqrt3)`$. Here $`r=\sqrt3`$, $`c=\cos(rt)=1/2`$ and $`u=\sin(rt)/r=1/2`$. Hence

```math
W=-64\cdot 1\cdot 4\cdot \frac14\cdot\frac1{64}=-1.
```

Every signed readout is bounded below by −1, so this extreme mean forces every one of the eight choices of sign and pulse to give signed readout −1 in the ideal experiment. When the waiting time triples, both conditional propagators equal minus the identity. The same device now gives zero.

## How much evidence is enough?

Suppose the ideal signed contrast has magnitude one and the systematic bias is zero. Set the false-alarm and miss probabilities to 0.05 each. The [bounded-score estimate](../science/sensitivity.md) gives a sufficient count of 27 independent trials after rounding up. This is a conservative bound. Halving a short interval in the sixth-order regime can instead multiply that sufficient trial count by about 4096 at fixed confidence. The peak and the short-time regime answer different experimental questions.

## Why a third interval cannot replace the fourth

In the dephasing example, a skeptic can select two endpoint phases from the bath eigenvectors and interpolate a middle phase at random. The [construction](../science/three.md) works for every choice of the two pulses on that grid, even with exact data. Switching the times between trials asks for a different kind of consistency. The [learning map](MILESTONES.md) separates these two questions at M24 and M25.

To reproduce the peak, run the [numerical checks](../verification/README.md). For a mathematical starting point, read the [bridge to causal breaks](BRIDGE.md).
