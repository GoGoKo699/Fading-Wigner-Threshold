# When random optical loss preserves Wigner negativity

Can rare good transmissions preserve a negative Wigner value after averaging, even if the receiver never learns which transmissions were good?

**A fading pure-loss channel makes every output Wigner function nonnegative exactly when its intensity transmission never exceeds one half, apart from events of probability zero. Any positive input mean photon budget gives the same boundary.**

| Transmission law | Output at arbitrarily small positive input energy |
| --- | --- |
| Intensity at most one half almost surely | Wigner function nonnegative everywhere |
| Positive probability above one half, finite support | Negativity possible with one fixed photon cutoff |
| Positive probability above one half, infinite support | Negativity possible, but no fixed photon cutoff suffices at all energies |

One optical mode undergoes random vacuum attenuation with real nonnegative amplitude and no phase drift. The input may depend on the law. The witness can occur far from the origin with extremely small magnitude. The theorem concerns the averaged output itself and gives no finite-shot detection rate.

## Reading routes

- [Scientific account](science/README.md) · [Why the best transmissions control the sign](science/parity.md) · [What a hard photon cutoff changes](science/cutoff.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The check evaluates the coherent ratio, verifies a degree-seven truncation by exact rational arithmetic and tests a vanishing-energy cubic at three scales.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
