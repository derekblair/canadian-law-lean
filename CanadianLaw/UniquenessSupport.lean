import Std

namespace CanadianLaw.UniquenessCertificate

/-- A structurally recursive merge; the fuel affects order but never membership. -/
def mergeFuel : Nat → List Nat → List Nat → List Nat
  | 0, xs, ys => xs ++ ys
  | _ + 1, [], ys => ys
  | _ + 1, xs, [] => xs
  | n + 1, x :: xs, y :: ys =>
    if x ≤ y then x :: mergeFuel n xs (y :: ys)
    else y :: mergeFuel n (x :: xs) ys

theorem mergeFuel_perm (n : Nat) (xs ys : List Nat) :
    (mergeFuel n xs ys).Perm (xs ++ ys) := by
  induction n generalizing xs ys with
  | zero => simp [mergeFuel]
  | succ n ih =>
    cases xs with
    | nil => simp [mergeFuel]
    | cons x xs =>
      cases ys with
      | nil => simp [mergeFuel]
      | cons y ys =>
        simp only [mergeFuel]
        split
        · exact List.Perm.cons x (ih xs (y :: ys))
        · exact List.perm_cons_append_cons y (ih (x :: xs) ys)

def strictlyIncreasing : List Nat → Bool
  | [] => true
  | [_] => true
  | a :: b :: rest => decide (a < b) && strictlyIncreasing (b :: rest)

theorem increasing_pairwise : ∀ xs : List Nat,
    strictlyIncreasing xs = true → xs.Pairwise (· < ·)
  | [], _ => .nil
  | [_], _ => by simp
  | a :: b :: rest, h => by
    have hs : a < b ∧ strictlyIncreasing (b :: rest) = true := by
      simpa [strictlyIncreasing] using h
    have tail := increasing_pairwise (b :: rest) hs.2
    rw [List.pairwise_cons] at tail ⊢
    refine ⟨?_, List.pairwise_cons.mpr tail⟩
    intro c hc
    rcases List.mem_cons.mp hc with hcb | hrest
    · simpa [hcb] using hs.1
    · exact Nat.lt_trans hs.1 (tail.1 c hrest)

theorem increasing_nodup (xs : List Nat) (h : strictlyIncreasing xs = true) :
    xs.Nodup := (increasing_pairwise xs h).imp (fun h => Nat.ne_of_lt h)

end CanadianLaw.UniquenessCertificate
