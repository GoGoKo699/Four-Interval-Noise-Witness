# Thirty milestones for the four-interval experiment

The first twelve milestones build the experimental model and the meaning of a common classical explanation. The remaining eighteen join the two proofs, the spin experiment and the cost of detecting a small signal. Each row names the earlier ideas it uses. The [review bridge](BRIDGE.md) connects M01–M08 to Section V.D and M09–M12 to Section VI.A. The later rows follow the project proofs.

## Background and experimental model

| ID | Central question | Understanding target and connection | Uses | Source |
| --- | --- | --- | --- | --- |
| M01 | What does a single trial measure? | Turn preparation, free evolution, pulses and a final outcome into one probability. This defines the data a simulation must reproduce. | — | [model](../science/model.md) |
| M02 | Where can an input be stored? | Trace out the probe and distinguish a bath marginal from a joint correlation. Their difference matters when the probe is randomized. | M01 | [witness](../science/witness.md) |
| M03 | What does a mixed bath guarantee? | Follow the joint identity through each unitary. This proves unitality of each complete probe program while allowing memory. | M01, M02 | [three](../science/three.md) |
| M04 | What is a timing grid? | Specify the free intervals shared by different pulse choices. This separates program changes from new sampling times. | M01 | [model](../science/model.md) |
| M05 | How can a classical source have memory? | Sample one correlated sequence of probe channels in advance. Temporal correlations need no feedback in this model. | M04 | [model](../science/model.md) |
| M06 | Why must the same law fit every input? | Compare a common label distribution with fitting each channel separately. Only the former is a test of one physical source. | M03, M05 | [model](../science/model.md) |
| M07 | How do opposite inputs reveal a linear response? | Subtract the outputs for two preparations to isolate the traceless part. Constant offsets then cancel even in nonunital channels. | M03, M06 | [witness](../science/witness.md) |
| M08 | Which rotations erase the probe on average? | Apply the phase and shift averages in sequence. Equalizing the diagonal blocks leaves precisely the bath marginal. | M02, M07 | [witness](../science/witness.md) |
| M09 | How can an intervention expose memory? | Relate the middle average to a causal break. Distinguish the averaged channel from the unitary implemented in a single run. | M05, M08 | [bridge](BRIDGE.md) |
| M10 | How does a bath basis control a Hamiltonian? | Diagonalize all bath coefficients together and draw the basis label once. This identifies a sufficient source of random histories. | M03, M05 | [model](../science/model.md) |
| M11 | What can invalidate that diagonalization? | Compare the bath drift with the coupling operators. Motion between interaction eigenstates can change a probe's history. | M10 | [spin](../science/spin.md) |
| M12 | What would constitute a sharp answer? | Combine the common-law requirement, pulse restrictions and bath assumptions into a sufficiency statement and a worst-case lower bound. | M04, M06, M09, M11 | [model](../science/model.md) |

## Results and interpretation

| ID | Central question | Understanding target and connection | Uses | Source |
| --- | --- | --- | --- | --- |
| M13 | Why does the central average kill every classical signal? | Condition on a channel trajectory and use trace preservation on the difference of inputs. This establishes the experimental zero. | M07, M08, M12 | [witness](../science/witness.md) |
| M14 | Which information survives in the joint model? | Compute the bath transfer after two intervals and the first pulse. It is the only part that can return across the middle average. | M02, M08, M13 | [witness](../science/witness.md) |
| M15 | Why invert the outer pulse? | Propagate the final observable backwards through the second half. Its bath projection gives the transfer evaluated at negative time. | M14 | [witness](../science/witness.md) |
| M16 | How does the sign of the contrast arise? | Multiply the two Taylor series and identify a signed squared norm. This converts a nonzero transfer into an observable separation. | M15 | [witness](../science/witness.md) |
| M17 | How can one test many couplings with one probe? | Use irreducibility to isolate bath coefficients by taking linear combinations of rotations in the proof. A nonzero combination requires a physical setting. | M10, M14 | [witness](../science/witness.md) |
| M18 | What creates a fourth-order signal? | Separate the two single-interval terms from the cross term at second order. This detects noncommuting coupling operators. | M16, M17 | [witness](../science/witness.md) |
| M19 | Why can the leading power increase to six? | Track one bath drift between two interactions. The double commutator reveals motion even for commuting couplings. | M11, M16, M18 | [witness](../science/witness.md) |
| M20 | How large can the response become? | Multiply the conditional spin propagators, evaluate the peak and compare a revival. A poorly chosen time can hide the same coupling. | M15, M19 | [spin](../science/spin.md) |
| M21 | How do the endpoints of a shorter grid supply phases? | Change the bath frame and resolve the first and third eigenbases. This leaves a single diagonal amplitude pair to simulate. | M03, M04, M12 | [three](../science/three.md) |
| M22 | When can a complex number be a phase average? | Use the arithmetic–geometric mean inequality to construct a two-point conditional law. This supplies genuine probabilities for the middle interval. | M21 | [three](../science/three.md) |
| M23 | Where does the unequal population weight go? | Track the extra identity and population terms through the two unitary pulses. Trace preservation and unitality eliminate the discrepancy. | M03, M07, M22 | [three](../science/three.md) |
| M24 | Why does the shorter simulation cover every program? | Check that its weights use only the three interactions. The spin violation and this shared distribution establish worst-case sharpness. | M20, M23 | [three](../science/three.md) |
| M25 | How can pooling timings change the answer? | Use a finite spectrum to constrain a single phase process across many grids. An echo then tests a stricter consistency condition. | M04, M24 | [three](../science/three.md) |
| M26 | How can the experiment work without knowing the best axis? | Average over probe orientations and use covariance of the adjoint action. The surviving squares quantify the leading signal. | M17, M18, M19 | [sensitivity](../science/sensitivity.md) |
| M27 | What makes the signal measurable? | Balance the Taylor remainder, systematic shifts and sampling fluctuations. This separates interval count from trial cost. | M20, M26 | [sensitivity](../science/sensitivity.md) |
| M28 | How close can a classical trajectory come? | Choose a common bath label and shared random signs. They reproduce the ordered moments needed for short-time evolution. | M05, M19 | [approximation](../science/approximation.md) |
| M29 | Why is the sixth power optimal in the drift regime? | Count time integrals and insertion powers together. Compare the uniform approximation with the measured gap in trace distance. | M16, M28 | [approximation](../science/approximation.md) |
| M30 | What can the experiment establish about nature? | Connect the sharp grid bound, the timing caveat and the sensitivity limit. Explain why rejecting preselected channels still leaves adaptive classical feedback open. | M13, M24, M25, M27, M29 | [model](../science/model.md) |

## Apply the final milestone

**Keep the first outcome.** For orthogonal axes and conditional speeds 1 and 2, choose three equal durations π/6. Then cos² x−cos² y = 1/2 and ‖X‖² = 3/16, giving an unnormalized rotation contrast −3/4. Explain why discarding the first outcome removes the dependence of the last signal on the middle control.

[Full derivation](../science/extension.md) · [Overview](../README.md)

## Apply the final milestone

Use X and Z for the two generators and take the bath Bloch vector along Y. Show why every two-step reset signal vanishes at equal speeds, and compute a third duration that distinguishes the bath after inserting one shared X rotation. Compare the answer for polarization along X+Z.

[Compare with the derivation](../science/polarization.md) · [Reproduce a finite case](../verification/check_polarization.py)
