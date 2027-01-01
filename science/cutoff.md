# What a hard photon cutoff changes

[Science guide](README.md) · [Checks](../verification/README.md)

## A polynomial form of parity

For a pure input supported on number states zero through d write f(x) = Σ cₖ x^k/√(k!), where cₖ are its number amplitudes. The squared norm is Σ |cₖ|². For fixed t the output parity, divided by the vacuum factor exp(−2|β|²), is

> `Σ from j = 0 to d of (1−2t²)^j |f^(j)(2 conjugate(β) t)|² / j!.`

Here f^(j) is a derivative, including f itself at j = 0. To prove this, use unnormalized coherent vectors with components u^k/√(k!). Between left and right vectors of amplitudes s and u, the scaled parity kernel after loss is

> `exp[2β t conjugate(s) + 2 conjugate(β) t u + (1−2t²) conjugate(s) u].`

Indeed the reflected coherent matrix element gives the bilinear coefficient −t², while the environment contributes 1−t². Expand the bilinear exponential first. Multiplication by u^j in the remaining generating series yields exactly the jth derivative against the input coefficients. The conjugate factor supplies its squared modulus. This proves the formula for any finite polynomial by coefficient comparison.

## Fixed cutoff with a finite support

Suppose the law has m distinct positive amplitudes, and q is one of them with q² > 1/2 and probability p. Zero amplitude may also occur. Put

> `g(x) = C x² (x−q) product over positive t ≠ q of (x−t)²,`  
> `f_R(x) = 1 + R g(x/R),           β = R/2.`

The real parameter R tends to infinity. Choose C so that p(2q²−1)|g′(q)|² > 1. All nonconstant coefficients of f_R tend to zero, since g has a double zero at the origin. Thus the normalized state has vanishing mean photon number at fixed cutoff 2m+1.

At each allowed amplitude t the zeroth term in the scaled parity is one. The first derivative equals g′(t), zero except at q. Every higher derivative vanishes in the limit due to its factor R^(1−j). The unnormalized average scaled parity consequently tends to 1−p(2q²−1)|g′(q)|² < 0. This uses the support points and one probability, with no observation of the realized t.

## Why infinite support forces a growing cutoff

Fix a cutoff d. Put R = 2|β| and absorb the phase of conjugate(β) into the polynomial coefficients. Let h(x) denote the resulting polynomial evaluated at Rx. In the derivative formula the jth term now has a factor R^(−2j) multiplying |h^(j)(t)|². For infinite support, E_t |h(t)|² is a positive definite norm squared on polynomials of degree at most d, since a nonzero polynomial has only finitely many roots. On this finite-dimensional space the sum over j ≥ 1 of E_t |h^(j)(t)|²/j! is at most a law-dependent constant C_d times that norm squared. For R ≥ 1 the scaled parity is therefore at least

> `(1 − C_d/R²) E_t |h(t)|².`

Thus all sufficiently distant points are nonnegative for every pure input at this cutoff and hence for every mixed input there.

On a bounded displacement disk, vacuum parity has a strictly positive minimum. Mean photon number at most E implies vacuum population at least 1−E and trace norm distance to vacuum at most 2√E. For example, purify the state and project the purification onto the vacuum factor to get this bound by contractivity. Output parity changes by at most this trace norm since the averaged channel is trace preserving and parity is bounded by one. For sufficiently small E the whole disk has positive parity. Together the two regions prove that no fixed d suffices on an infinite support as E tends to zero. The [threshold theorem](parity.md) ensures finite witnesses at each positive E if the good tail exists.

## Complete loss mixed with perfect transmission

For perfect transmission probability p strictly between zero and one and otherwise vacuum replacement, the fixed cutoff three above is minimal for arbitrarily small mean energy. To see necessity it suffices to exclude normalized pure inputs with cutoff two and mean tending to zero. Indeed if a mixed state of mean at most E had a negative value, minimizing that same linear expectation over the compact energy-constrained set would give a pure minimizer. An extreme point of rank at least two admits a nonzero Hermitian perturbation on its support preserving trace and mean, by the dimension of the Hermitian space. Both small signs keep positivity, contradicting extremality.

Write f(x) = a + bx + cx². Along such a sequence b and c tend to zero. The displacement variable u = 2 conjugate(β) must tend to infinity in modulus by the bounded-disk argument. Negativity would require

> `|f′(u)|² − |f(u)|² > (1−p)/p,`

by the polynomial formula and nonnegativity of the second-derivative term. But f′(u) = 2(f(u)−a)/u − b. Hence |f′(u)| ≤ ε |f(u)| + δ with ε = 2/|u| and δ = 2|a|/|u| + |b|, both tending to zero. Maximizing (εx+δ)²−x² over x ≥ 0 gives δ²/(1−ε²) once ε < 1. This contradicts the fixed positive lower bound.

For p = 1/2 one explicit cubic is f_R(x) = 1 + 2R (x/R)² (x/R−1). Its scaled parity tends to −1. The physical parity still contains the vacuum factor, which can be tiny. A small mean photon cost does not imply a large experimental signal.
