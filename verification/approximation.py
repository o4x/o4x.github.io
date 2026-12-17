from fractions import Fraction


cutoff = Fraction(2, 3)
for optimum in (2, 3):
    for score in range(optimum + 1):
        best_ratio = Fraction(score, optimum)
        if best_ratio > cutoff:
            assert (score > 2) == (optimum == 3)
    assert Fraction(2, optimum) >= cutoff
print("All seven nonnegative score/optimum pairs checked; score 2 overlaps at equality.")
