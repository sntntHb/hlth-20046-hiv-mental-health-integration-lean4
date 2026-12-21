import random
from fractions import Fraction

def pop_vs(v, q, a0, a1):
    return v * ((1 - q) * a0 + q * a1)

def reff(c, bU, bS, V):
    return c * (V * bS + (1 - V) * bU)

def main():
    rng = random.Random(20046)
    for _ in range(5000):
        v = Fraction(rng.randint(50, 99), 100)
        q = Fraction(rng.randint(5, 60), 100)
        a1 = Fraction(rng.randint(10, 50), 100)
        a0 = a1 + Fraction(rng.randint(5, 45), 100)
        assert v * a0 - pop_vs(v, q, a0, a1) == v * q * (a0 - a1) > 0

        # Retention-adherence supermodularity
        r, dr = Fraction(rng.randint(20, 70), 100), Fraction(rng.randint(1, 20), 100)
        a, da = Fraction(rng.randint(20, 70), 100), Fraction(rng.randint(1, 20), 100)
        assert (r + dr) * (a + da) - r * a == r * da + a * dr + dr * da > r * da + a * dr

        # Integrated vs siloed referral gain
        rhoRef = Fraction(rng.randint(5, 45), 100)
        rhoInt = rhoRef + Fraction(rng.randint(5, 50), 100)
        Vref = pop_vs(v, q, a0, a1 + rhoRef * da)
        Vint = pop_vs(v, q, a0, a1 + rhoInt * da)
        assert Vint - Vref == v * q * (rhoInt - rhoRef) * da > 0

        # U=U epidemic threshold crossing
        c = Fraction(rng.randint(15, 50), 10)
        bS = Fraction(rng.randint(0, 10), 100)
        bU = bS + Fraction(rng.randint(50, 100), 100)
        assert reff(c, bU, bS, Vref) - reff(c, bU, bS, Vint) == c * (bU - bS) * (Vint - Vref) > 0
        assert (reff(c, bU, bS, Vint) < 1) == ((c * bU - 1) / (c * (bU - bS)) < Vint)

        # Task-shifting cost-effectiveness dominance
        Ctask = Fraction(rng.randint(10, 100), 1)
        Cspec = Ctask + Fraction(rng.randint(10, 200), 1)
        assert Ctask / (rhoInt * da) < Cspec / (rhoRef * da)

    # Exact Lean RatQ witness
    c, bU, bS = Fraction(3), Fraction(1), Fraction(0)
    v, q, a0, a1, da = Fraction(9, 10), Fraction(2, 5), Fraction(4, 5), Fraction(2, 5), Fraction(2, 5)
    rhoRef, rhoInt = Fraction(1, 4), Fraction(3, 4)
    Vref = pop_vs(v, q, a0, a1 + rhoRef * da)
    Vint = pop_vs(v, q, a0, a1 + rhoInt * da)
    assert reff(c, bU, bS, Vref) > 1 and reff(c, bU, bS, Vint) < 1
    print("HLTH-20046 VERIFY_ALL_PASS (5000 randomized Fraction trials + exact witness)")

if __name__ == "__main__":
    main()
