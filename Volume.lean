import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Algebra after slicing a Euclidean ball in a periodic room.
    The volume formula is an input. No geometric or Ricci flow theorems are assumed or proved. -/
namespace Room
noncomputable def fraction (u : ℝ) : ℝ := (3*u - u^3)/2
noncomputable def kept (L r : ℝ) := fraction (min 1 (L / (2*r)))
noncomputable def slab (r h : ℝ) := 2*(r^2*h - h^3/3) -- volume divided by pi

theorem normalize (r h : ℝ) (hr : 0 < r) :
    slab r h / (4*r^3/3) = fraction (h/r) := by
  unfold slab fraction
  field_simp
  ring

theorem thin (L r : ℝ) : slab r (L/2) = L*(r^2-L^2/12) := by
  unfold slab
  ring

theorem dilation (L r s : ℝ) (hs : 0 < s) : kept (s*L) (s*r) = kept L r := by
  have hd : s*L/(2*(s*r)) = L/(2*r) := by
    rw [show 2*(s*r) = s*(2*r) by ring, mul_div_mul_left _ _ hs.ne']
  unfold kept
  rw [hd]

theorem deficit (u : ℝ) : 1 - fraction u = (1-u)^2*(2+u)/2 := by
  unfold fraction
  ring

theorem full (L r : ℝ) (hL : 0 < L) (hr : 0 < r) :
    kept L r = 1 ↔ 2*r ≤ L := by
  have hp : 0 < 2*r := by positivity
  unfold kept
  constructor
  · intro h
    by_contra! hlt
    have hq := (div_lt_one hp).mpr hlt
    rw [min_eq_right hq.le] at h
    have hh := deficit (L/(2*r))
    have hn : 0 < (1-L/(2*r))^2*(2+L/(2*r))/2 := by
      have hd : 0 < 1-L/(2*r) := by linarith
      positivity
    linarith
  · intro h
    rw [min_eq_left ((one_le_div hp).mpr h)]
    norm_num [fraction]

theorem monotone (u v : ℝ) (hu : 0 ≤ u) (huv : u < v) (hv : v ≤ 1) :
    fraction u < fraction v := by
  have h : 0 < 3 - v^2 - v*u - u^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hv) (show 0 ≤ v by linarith),
      mul_nonneg (sub_nonneg.mpr hv) hu, mul_nonneg (show 0 ≤ 1-u by linarith) hu]
  have hx : 0 < (v-u)*(3-v^2-v*u-u^2) := mul_pos (by linarith) h
  unfold fraction
  linarith

theorem loop_bound (L r k : ℝ) (hL : 0 < L) (hr : 0 < r) (hk : k ≤ kept L r) :
    4*k/3 ≤ L/r := by
  have hn : 0 < min 1 (L/(2*r)) := lt_min (by norm_num) (by positivity)
  have he : L/r = 2*(L/(2*r)) := by field_simp
  unfold kept fraction at hk
  linarith [pow_pos hn 3, min_le_right (1:ℝ) (L/(2*r))]

theorem one_metre : kept 1 1 = 11/16 := by norm_num [kept, fraction, min_def]
theorem narrow : kept (1/5) 1 = 299/2000 := by norm_num [kept, fraction, min_def]
end Room
#print axioms Room.normalize
#print axioms Room.thin
#print axioms Room.dilation
#print axioms Room.deficit
#print axioms Room.full
#print axioms Room.monotone
#print axioms Room.loop_bound
#print axioms Room.one_metre
#print axioms Room.narrow
