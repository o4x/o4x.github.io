import Std

namespace CubicGap

def chord (a c x : Int) : Int :=
  a^3 + (x-a) * (a^2 + a*c + c^2)

theorem endpoints (a c : Int) :
    chord a c a = a^3 ∧ chord a c c = c^3 := by
  unfold chord
  constructor <;> grind

theorem factor (a c x : Int) :
    x^3 - chord a c x = (x-a) * (x-c) * (a+x+c) := by
  unfold chord
  grind

theorem on_chord (a c x : Int) (ha : x ≠ a) (hc : x ≠ c) :
    x^3 = chord a c x ↔ a+x+c = 0 := by
  have h := factor a c x
  have hz : (x-a) * (x-c) * (a+x+c) = 0 ↔ a+x+c = 0 := by
    rw [Int.mul_eq_zero, Int.mul_eq_zero]
    omega
  omega

theorem separation (a c x : Int) (ha : x ≠ a) (hc : x ≠ c)
    (hs : a+x+c ≠ 0) : 1 ≤ (x^3 - chord a c x).natAbs := by
  have h := mt (on_chord a c x ha hc).mp hs
  omega

theorem unique_exception (a c x y : Int)
    (xa : x ≠ a) (xc : x ≠ c) (ya : y ≠ a) (yc : y ≠ c)
    (hx : x^3 = chord a c x) (hy : y^3 = chord a c y) : x = y := by
  have := (on_chord a c x xa xc).mp hx
  have := (on_chord a c y ya yc).mp hy
  omega

end CubicGap
