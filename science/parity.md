# Why the best transmissions control the sign

[Science guide](README.md) · [Next](cutoff.md)

## The threshold

Let t in [0,1] be a random amplitude with arbitrary known probability law. Conditional on t, a beam splitter mixes the input mode with vacuum, transmitting amplitude t and discarding the other output. The intensity is t². Write Λ for the average channel, with no classical flag. For a complex displacement β use the convention

> `Π(β) = D(β) (−1)^N D(β)†,      W(β) = (2/π) tr[ρ Π(β)],`

where N is photon number, D is the usual displacement and ρ here denotes the state whose Wigner function is evaluated. Parity has norm one. Define T as the essential supremum of t, so every left neighborhood of T carries positive probability.

**Theorem.** For every fixed E > 0, some input of mean photon number at most E has an averaged output with a strictly negative Wigner value if and only if T² > 1/2. A finite superposition of number states suffices at each E. Whether one fixed cutoff suffices as E vanishes is answered [separately](cutoff.md).

## Why all smaller transmissions wash out negativity

For a fixed t and an input number state k, the transmitted count has the binomial distribution with success probability t². Its expected parity is (1−2t²)^k. Off-diagonal input entries do not contribute to parity at zero since attenuation preserves number differences. Thus zero-displacement output parity is nonnegative on every state if t² ≤ 1/2. At equality interpret the zeroth power as one. Displacing the input by −β/t displaces the output by −β for t > 0, so the argument applies at every β. At t = 0 the output is vacuum. Averaging nonnegative functions proves necessity.

## A witness that selects a rare upper edge

Use the normalized vacuum and the coherent state of real amplitude z > 0 as two test vectors. The scaled form of Λ acting on input outer products followed by parity at real β, in this ordered pair of vectors, has rows (1, A) and (A, B) after division by the vacuum factor exp(−2β²). The entries are

> `A = exp(−z²/2) E_t exp(2βtz),`  
> `B = E_t exp(4βtz − 2t²z²).`

These are matrix elements of the quadratic form in a nonorthogonal pair. No orthonormal eigenvalue interpretation is needed. To verify the formulas, vacuum attenuation sends the coherent vector to a product of amplitudes tz and √(1−t²)z, up to a sign in the unused arm. The vacuum cross term picks up their environment overlap exp(−(1−t²)z²/2). On the observed arm, displaced parity reflects a real coherent amplitude x into 2β−x. The diagonal contribution is exp(−2(β−tz)²). This gives the displayed entries after rescaling.

Choose β = 2z. For a continuous increasing function h on [0,1], the log of E_t exp(z² h(t)), divided by z², tends to h(T). The upper estimate follows from t ≤ T almost surely. Restricting the expectation to the positive-probability interval above T−δ proves the reverse estimate on letting δ decrease to zero. In particular h(t) = 4t and h(t) = 8t−2t² are increasing. Consequently

> `lim ln(A²/B)/z² = 2(−1/2 + 4T) − (8T−2T²) = 2T²−1.`

If T² > 1/2, then A² > B eventually. The input vector equal to the coherent state minus A times vacuum has scaled parity B−A² before normalization. The same coefficient A is used for every realization. No event is accepted or rejected.

The squared norm is 1 + A² − 2A exp(−z²/2). The normalized mean photon number is z² divided by this norm, because vacuum contributes no number matrix elements. It tends to zero since ln A / z² tends to 4T−1/2 > 0. Thus for arbitrarily small positive E we can first leave strict energy slack and attain strict negativity. Projecting this vector onto increasing finite number cutoffs and normalizing preserves the sign eventually by norm convergence and bounded parity. Its mean also converges by the finite first moment. This proves the theorem. At E = 0 the sole admissible input is vacuum.

## A case missed at the origin

For equal probabilities of complete loss and perfect transmission, origin parity of the averaged output is (1 + input parity)/2, always nonnegative. Yet taking z = 2, β = 4 yields A²/B about 27.30. A deterministic beam splitter at the same mean intensity, one half, cannot reproduce the sign. The [finite-cutoff proof](cutoff.md) gives exact polynomial examples.
