from fractions import Fraction as F
from math import exp, factorial


def partial(order, x):
    return sum(F(x**j, factorial(j)) for j in range(order+1))


def main():
    z, beta = 2, 4
    a = exp(-z*z/2)*(1+exp(2*z*beta))/2
    b = (1+exp(4*beta*z-2*z*z))/2
    assert 27.29 < a*a/b < 27.31

    # Use the unnormalized coherent polynomial truncated at degree seven.
    k = 7
    a7 = (1+partial(k,16))/2
    b7 = (partial(k,4)+sum(F((-4)**j,factorial(j))*partial(k-j,16)**2
                           for j in range(k+1)))/2
    assert b7 < a7*a7

    # Cubic f_R(x) = 1 - 2x^2/R + 2x^3/R^2, half erasure.
    for r in (10,100,1000):
        norm2 = 1+F(8,r**2)+F(24,r**4)
        energy = (F(16,r**2)+F(72,r**4))/norm2
        identity = 1-4+F(32,r**2)-F(24,r**4)
        assert (norm2+identity)/2 == -1+F(20,r**2) < 0
        assert energy < F(17,r**2)
    print("Coherent, degree-seven and cubic witnesses verified")


if __name__ == "__main__":
    main()
