# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 9 questions build the model needed to understand the result. The remaining 21 follow its proof and implications, from how attenuation changes displaced parity to the distinction between finite and infinite fading support. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | Which transmission is random? | Amplitude t and intensity t² represent distinct quantities. |
| M02 | M01 | What does the beam splitter discard? | The lost mode carries away part of the signal. |
| M03 | M02 | Why does coherence survive partially? | Environment overlap multiplies the off-diagonal term. |
| M04 | M03 | What is hidden from the receiver? | The output averages over all transmissions with no flag. |
| M05 | M04 | How is Wigner sign measured? | Displaced parity has exactly that sign in the stated convention. |
| M06 | M05 | Which vacuum factor matters? | A positive Gaussian can be divided out when testing a sign. |
| M07 | M06 | What does the mean budget allow? | Rare high occupations can coexist with a small expectation. |
| M08 | M07 | How does a cutoff differ? | A finite photon range constrains every occupied level. |
| M09 | M08 | Why can one displacement mislead? | The origin can remain nonnegative even when a distant point is negative. |

## Results · [Why the best transmissions control the sign](../science/parity.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M10 | M09 | How does a photon count change? | Binomial thinning gives the parity generating function. |
| M11 | M10 | Why does half transmission matter? | Each diagonal parity coefficient becomes nonnegative below that intensity. |
| M12 | M11 | How does the statement reach every point? | Input displacement turns each fixed output test into an origin test. |
| M13 | M12 | Why can one mix these conclusions? | A convex average preserves pointwise positivity. |
| M14 | M13 | What subspace can witness failure? | A coherent state and vacuum span a two-vector quadratic form. |
| M15 | M14 | How is the cross term calculated? | The environment overlap combines with the reflected amplitude. |
| M16 | M15 | What selects the largest transmission? | A displacement proportional to signal amplitude makes both exponents increasing. |
| M17 | M16 | Why is a rare tail enough? | Its fixed positive probability has zero leading log cost. |
| M18 | M17 | Which coefficient gives negativity? | Subtracting the cross coefficient times vacuum minimizes the form. |
| M19 | M18 | Why does the mean vanish? | The growing vacuum coefficient dominates the norm. |
| M20 | M19 | How can the witness be finite? | Strict sign and energy slack survive sufficiently late truncation. |

## Results · [What a hard photon cutoff changes](../science/cutoff.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M21 | M20 | What does a polynomial encode? | Its weighted coefficients are the number-state amplitudes. |
| M22 | M21 | Where do derivatives come from? | Expanding the two-variable kernel supplies all finite-cutoff contributions. |
| M23 | M22 | Which fading points need simple roots? | A good transmission contributes a negative first derivative term. |
| M24 | M23 | What cancels unwanted derivatives? | Double roots suppress the remaining support points. |
| M25 | M24 | How does the polynomial approach vacuum? | The lack of a linear term makes every excitation shrink under rescaling. |
| M26 | M25 | What changes for infinite support? | A nonzero bounded-degree polynomial cannot vanish throughout the law. |
| M27 | M26 | Why do distant displacements stop helping? | At fixed cutoff the derivative terms decay relative to a positive norm. |
| M28 | M27 | How is the remaining disk covered? | Closeness in trace norm preserves its positive vacuum minimum. |
| M29 | M28 | What is sharp for binary erasure? | A cubic suffices and every quadratic fails at sufficiently low mean. |
| M30 | M29 | What is the remaining experimental cost? | Negativity can survive while its observable size becomes extremely small. |
