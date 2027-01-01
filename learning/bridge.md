# From the background to the result

[Milestones](README.md) · [Scientific account](../science/README.md)

## Starting point

Christian Weedbrook, Stefano Pirandola, Raúl García-Patrón, Nicolas J. Cerf, Timothy C. Ralph, Jeffrey H. Shapiro and Seth Lloyd, [Gaussian Quantum Information](https://arxiv.org/pdf/1110.3234v1). Sections II.A and II.B introduce phase space, coherent states and Gaussian transformations. Use coherent amplitude coordinates here, with vacuum Wigner function (2/π) exp(−2|β|²).

A beam splitter fed by a coherent signal and vacuum gives a product of two coherent states. Tracing out the reflected arm leaves an attenuated amplitude. For a superposition, the same trace also multiplies its off-diagonal terms by an overlap. Dropping that overlap gives a different channel.

At β = 0 a single photon has parity 1−2t² after attenuation. An equal mixture of vacuum replacement and perfect transmission sends this parity to zero. More generally, for any input the same mixture gives an average origin parity between zero and one. Looking only at that point would miss all negativity.

At β = 4 the vacuum factor is exp(−32). Divide out this positive number when testing the sign. A state with a dominant vacuum component and a carefully chosen small coherent component can interfere destructively at that point. Follow the [pair of test vectors](../science/parity.md), then the [photon cutoff argument](../science/cutoff.md) for what the small component must contain.
