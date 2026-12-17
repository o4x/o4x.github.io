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

abbrev Region := Int → Int → Bool

/-- Every lattice point of a segment between two included sites is included.
The coefficients are unnormalized barycentric weights. -/
def Convex (p : Region) : Prop :=
  ∀ a b c d x y u v : Int, p a b → p c d →
    0 ≤ u → 0 ≤ v → 0 < u+v →
    (u+v)*x = u*a+v*c → (u+v)*y = u*b+v*d → p x y

def height (x : Int) := 8*x^3

theorem chord_mem {p : Region} (hp : Convex p) (a c x : Int)
    (ha : p a (height a)) (hc : p c (height c)) (l : a < x) (r : x < c) :
    p x (8*chord a c x) := by
  apply hp a _ c _ x _ (c-x) (x-a) ha hc (by omega) (by omega) (by omega)
  · grind
  · unfold height chord
    grind

theorem guard_mem {p : Region} (hp : Convex p) (x h y : Int)
    (hx : p x h) (hy : p x y) (gap : h+2 ≤ y ∨ y+2 ≤ h) :
    p x (h+2) ∨ p x (h-2) := by
  rcases gap with up | down
  · left
    apply hp x h x y x _ (y-h-2) 2 hx hy (by omega) (by omega) (by omega) <;> grind
  · right
    apply hp x h x y x _ (h-y-2) 2 hx hy (by omega) (by omega) (by omega) <;> grind

structure Site where
  x : Int
  y : Int
  weight : Int

def encode : List Int → List Site
  | [] => []
  | x :: xs =>
    let h := height x
    ⟨x,h,1⟩ :: ⟨x,h+2,-1⟩ :: ⟨x,h-2,-1⟩ :: encode xs

theorem size (xs : List Int) : (encode xs).length = 3 * xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [encode, ih]; omega

def score (p : Region) (sites : List Site) : Int :=
  (sites.map fun s => if p s.x s.y then s.weight else 0).sum

def free (p : Region) (x : Int) : Bool :=
  p x (height x) && !p x (height x+2) && !p x (height x-2)

theorem count_upper (p : Region) (xs : List Int) :
    score p (encode xs) ≤ (xs.filter (free p)).length := by
  induction xs with
  | nil => simp [score, encode]
  | cons x xs ih =>
    unfold score at *
    simp only [encode, List.map_cons, List.sum_cons, List.filter_cons, free]
    split <;> simp_all only [Bool.and_eq_true, Bool.not_eq_true'] <;> grind

def ThreeSum (xs : List Int) : Prop :=
  ∃ a ∈ xs, ∃ x ∈ xs, ∃ c ∈ xs, a < x ∧ x < c ∧ a+x+c = 0

theorem count_free {p : Region} (hp : Convex p) (xs : List Int) (nd : xs.Nodup) :
    (xs.filter (free p)).length ≤ 3 ∧
    (¬ ThreeSum xs → (xs.filter (free p)).length ≤ 2) := by
  let ys := xs.filter (free p)
  change ys.length ≤ 3 ∧ (¬ ThreeSum xs → ys.length ≤ 2)
  by_cases empty : ys = []
  · simp [empty]
  let a := ys.min empty
  let c := ys.max empty
  have clean (x) (hx : x ∈ ys) : x ∈ xs ∧ p x (height x) ∧
      p x (height x+2) = false ∧ p x (height x-2) = false := by
    simp [ys, free] at hx
    exact ⟨hx.1, hx.2.1.1, hx.2.1.2, hx.2.2⟩
  have ha := clean a (List.min_mem empty)
  have hc := clean c (List.max_mem empty)
  have middle (x) (hx : x ∈ ys) (xa : x ≠ a) (xc : x ≠ c) :
      ThreeSum xs ∧ x = -a-c := by
    have l : a ≤ x := List.min_le_of_mem hx
    have r : x ≤ c := List.le_max_of_mem hx
    have hx' := clean x hx
    have h := chord_mem hp a c x ha.2.1 hc.2.1 (by omega) (by omega)
    have eq : x^3 = chord a c x := by
      apply Classical.byContradiction
      intro ne
      have bad := guard_mem hp x _ _ hx'.2.1 h (by unfold height; omega)
      simp [hx'.2.2.1, hx'.2.2.2] at bad
    have zero := (on_chord a c x xa xc).mp eq
    exact ⟨⟨a, ha.1, x, hx'.1, c, hc.1, by omega, by omega, zero⟩, by omega⟩
  have unique : ys.Nodup := List.Nodup.sublist (List.filter_sublist) nd
  constructor
  · suffices ys ⊆ [a,c,-a-c] from unique.length_le_of_subset this
    intro x hx
    simp
    grind
  · intro no
    suffices ys ⊆ [a,c] from unique.length_le_of_subset this
    intro x hx
    simp
    grind

private theorem between (u v a b x l r : Int)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (pos : 0 < u+v)
    (eq : (u+v)*x = u*a+v*b)
    (ha : l ≤ a ∧ a ≤ r) (hb : l ≤ b ∧ b ≤ r) : l ≤ x ∧ x ≤ r := by
  have := Int.mul_le_mul_of_nonneg_left ha.1 hu
  have := Int.mul_le_mul_of_nonneg_left hb.1 hv
  have := Int.mul_le_mul_of_nonneg_left ha.2 hu
  have := Int.mul_le_mul_of_nonneg_left hb.2 hv
  constructor <;> apply Int.le_of_mul_le_mul_left _ pos <;> rw [eq, Int.add_mul] <;> omega

def strip (a c : Int) : Region := fun x y =>
  decide ((a ≤ x ∧ x ≤ c) ∧ (-1 ≤ y - 8*chord a c x ∧ y - 8*chord a c x ≤ 1))

theorem strip_convex (a c : Int) : Convex (strip a c) := by
  intro i j k l x y u v h₁ h₂ hu hv pos ex ey
  simp only [strip, decide_eq_true_eq] at h₁ h₂ ⊢
  refine ⟨between u v i k x a c hu hv pos ex h₁.1 h₂.1, ?_⟩
  apply between u v _ _ _ _ _ hu hv pos _ h₁.2 h₂.2
  unfold chord
  grind

theorem no_guards (a c x : Int) :
    strip a c x (height x+2) = false ∧ strip a c x (height x-2) = false := by
  constructor <;> apply Bool.eq_false_iff.mpr <;> intro h <;>
    unfold strip height at h <;> have bounds := of_decide_eq_true h <;> omega

theorem strip_score (a c : Int) (xs : List Int) :
    score (strip a c) (encode xs) =
      (xs.filter fun x => strip a c x (height x)).length := by
  induction xs with
  | nil => simp [score, encode]
  | cons x xs ih =>
    unfold score at *
    simp only [encode, List.map_cons, List.sum_cons, List.filter_cons,
      (no_guards a c x).1, (no_guards a c x).2]
    split <;> simp_all <;> omega

private theorem hit (a c x : Int) (xs : List Int) (hx : x ∈ xs)
    (l : a ≤ x) (r : x ≤ c) (eq : x^3 = chord a c x) :
    x ∈ xs.filter (fun z => strip a c z (height z)) := by
  simp [strip, height, hx, l, r, eq]

private theorem ends (a c : Int) (xs : List Int) (ha : a ∈ xs) (hc : c ∈ xs)
    (lt : a < c) : [a,c] ⊆ xs.filter (fun z => strip a c z (height z)) := by
  have := hit a c a xs ha (by omega) (by omega) (endpoints a c).1.symm
  have := hit a c c xs hc (by omega) (by omega) (endpoints a c).2.symm
  intro z hz
  simp at hz
  grind

theorem attain_three (xs : List Int) (yes : ThreeSum xs) :
    ∃ a c : Int, a < c ∧ 3 ≤ score (strip a c) (encode xs) := by
  obtain ⟨a, ha, x, hx, c, hc, l, r, zero⟩ := yes
  refine ⟨a, c, by omega, ?_⟩
  have he := ends a c xs ha hc (by omega)
  have hm := hit a c x xs hx (by omega) (by omega)
    ((on_chord a c x (by omega) (by omega)).mpr zero)
  have sub : [x,a,c] ⊆ xs.filter (fun z => strip a c z (height z)) := by
    intro z hz
    rcases List.mem_cons.mp hz with h | h
    · exact h ▸ hm
    · exact he h
  have nd : [x,a,c].Nodup := by simp; omega
  have h := nd.length_le_of_subset sub
  simp only [List.length_cons, List.length_nil] at h
  rw [strip_score]
  omega

theorem attain_two (xs : List Int) (nd : xs.Nodup) (len : 2 ≤ xs.length) :
    ∃ a c : Int, a < c ∧ 2 ≤ score (strip a c) (encode xs) := by
  have pair : ∃ a ∈ xs, ∃ c ∈ xs, a < c := by
    match xs with
    | [] | [_] => simp at len
    | x :: y :: ys =>
      have ne : x ≠ y := by
        intro e
        exact (List.nodup_cons.mp nd).1 (by simp [e])
      by_cases h : x < y
      · exact ⟨x, by simp, y, by simp, h⟩
      · exact ⟨y, by simp, x, by simp, by omega⟩
  obtain ⟨a, ha, c, hc, lt⟩ := pair
  refine ⟨a, c, lt, ?_⟩
  have distinct : [a,c].Nodup := by simp; omega
  have h := distinct.length_le_of_subset (ends a c xs ha hc lt)
  simp only [List.length_cons, List.length_nil] at h
  rw [strip_score]
  omega

/-- A nondegenerate parallelogram attains the upper bound over all segment-closed
regions. This sandwich also covers every intermediate family of shapes. -/
def Optimum (sites : List Site) (k : Int) : Prop :=
  (∀ p, Convex p → score p sites ≤ k) ∧
  ∃ a c : Int, a < c ∧ Convex (strip a c) ∧ score (strip a c) sites = k

theorem reduction (xs : List Int) (nd : xs.Nodup) (len : 3 ≤ xs.length) :
    (encode xs).length = 3 * xs.length ∧
    (ThreeSum xs → Optimum (encode xs) 3) ∧
    (¬ ThreeSum xs → Optimum (encode xs) 2) := by
  refine ⟨size xs, ?_, ?_⟩
  · intro yes
    have upper (p) (hp : Convex p) : score p (encode xs) ≤ 3 := by
      have := count_upper p xs
      have := (count_free hp xs nd).1
      omega
    obtain ⟨a,c,lt,h⟩ := attain_three xs yes
    exact ⟨upper, a, c, lt, strip_convex a c, Int.le_antisymm (upper _ (strip_convex a c)) h⟩
  · intro no
    have upper (p) (hp : Convex p) : score p (encode xs) ≤ 2 := by
      have := count_upper p xs
      have := (count_free hp xs nd).2 no
      omega
    obtain ⟨a,c,lt,h⟩ := attain_two xs nd (by omega)
    exact ⟨upper, a, c, lt, strip_convex a c, Int.le_antisymm (upper _ (strip_convex a c)) h⟩

structure HalfPlane where
  dx : Int
  dy : Int
  bound : Int

def intersection (walls : List HalfPlane) : Region := fun x y =>
  walls.all fun w => decide (w.dx*x + w.dy*y ≤ w.bound)

theorem intersection_convex (walls : List HalfPlane) : Convex (intersection walls) := by
  intro a b c d x y u v h₁ h₂ hu hv pos ex ey
  simp only [intersection, List.all_eq_true, decide_eq_true_eq] at h₁ h₂ ⊢
  intro w hw
  have left := Int.mul_le_mul_of_nonneg_left (h₁ w hw) hu
  have right := Int.mul_le_mul_of_nonneg_left (h₂ w hw) hv
  apply Int.le_of_mul_le_mul_left _ pos
  have lin : (u+v)*(w.dx*x+w.dy*y) =
      u*(w.dx*a+w.dy*b)+v*(w.dx*c+w.dy*d) := by grind
  rw [lin, Int.add_mul]
  omega

def walls (a c : Int) : List HalfPlane :=
  let m := 8*(a^2+a*c+c^2)
  let b := 8*a^3-m*a
  [⟨-1,0,-a⟩, ⟨1,0,c⟩, ⟨-m,1,b+1⟩, ⟨m,-1,1-b⟩]

theorem walls_strip (a c : Int) : intersection (walls a c) = strip a c := by
  funext x y
  apply Bool.eq_iff_iff.mpr
  simp [intersection, walls, strip, chord]
  grind

theorem polygon_optimum {sites : List Site} {k : Int} (opt : Optimum sites k) :
    (∀ cuts, score (intersection cuts) sites ≤ k) ∧
    ∃ a c : Int, a < c ∧ score (intersection (walls a c)) sites = k := by
  obtain ⟨upper, a, c, lt, _, hitScore⟩ := opt
  exact ⟨fun cuts => upper _ (intersection_convex cuts), a, c, lt, by rw [walls_strip, hitScore]⟩

/-- Unit cost for each integer addition, subtraction and multiplication.
Reads, constants and output allocation are excluded from this arithmetic count. -/
private def op (f : Int → Int → Int) (a b : Int) : StateM Nat Int := do
  modify (· + 1)
  return f a b

def construct : List Int → StateM Nat (List Site)
  | [] => pure []
  | x :: xs => do
    let square ← op (· * ·) x x
    let cube ← op (· * ·) square x
    let h ← op (· * ·) 8 cube
    let up ← op (· + ·) h 2
    let down ← op (· - ·) h 2
    let rest ← construct xs
    return ⟨x,h,1⟩ :: ⟨x,up,-1⟩ :: ⟨x,down,-1⟩ :: rest

theorem arithmetic_cost (xs : List Int) (start : Nat) :
    (construct xs).run start = (encode xs, start + 5 * xs.length) := by
  induction xs generalizing start with
  | nil => rfl
  | cons x xs ih =>
    have h : 8*(x*x*x) = height x := by unfold height; grind
    change (⟨x,8*(x*x*x),1⟩ :: ⟨x,8*(x*x*x)+2,-1⟩ :: ⟨x,8*(x*x*x)-2,-1⟩ ::
      ((construct xs).run (start+5)).1, ((construct xs).run (start+5)).2) = _
    rw [ih, h]
    simp [encode]
    omega

theorem signed_enclosure (xs : List Int) (nd : xs.Nodup) (len : 3 ≤ xs.length) :
    let (sites, cost) := (construct xs).run 0
    cost = 5 * xs.length ∧ sites.length = 3 * xs.length ∧
    (ThreeSum xs → Optimum sites 3) ∧ (¬ ThreeSum xs → Optimum sites 2) := by
  rw [arithmetic_cost, Nat.zero_add]
  exact ⟨rfl, reduction xs nd len⟩

end CubicGap
