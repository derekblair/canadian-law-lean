import CanadianLaw.CriminalCode.Support
import CanadianLaw.CriminalCode.DefinitionGraph

/-!
# Criminal Code tranche-2 support

Hand-written helpers for the generated tranche-2 modules. Tranche 2 extends
the joined catalogue (tranche 1's nodes, then tranche 2's); every tranche-1
certificate stays valid and is reused, never re-checked. Large kernel
certificates are chunked: no single `decide` walks a whole list. An `all`
certificate composes with `all_of_take_drop`; a filter-map certificate
(repealed coordinates, kind lists, section views) composes by rewriting with
`tail_split` splits, distributing over the appends, then rewriting each chunk.
-/

namespace CanadianLaw.CriminalCode.Tranche2

/-- A list-all certificate from a take/drop split: both halves checked, the
whole list checked. The tranche-2 chunking primitive. -/
theorem all_of_take_drop {α : Type} {xs : List α} {P : α → Bool} {n : Nat}
    (h1 : (xs.take n).all P = true) (h2 : (xs.drop n).all P = true) : xs.all P = true := by
  rw [← List.take_append_drop n xs, List.all_append, h1, h2]
  rfl

/-- A list from offset `off` is its next `n` elements followed by the rest. -/
theorem tail_split {α : Type} (xs : List α) (off n : Nat) :
    xs.drop off = (xs.drop off).take n ++ xs.drop (off + n) := by
  rw [← List.drop_drop, List.take_append_drop]

/-- Filtering provisions by kind is filtering their kinds: links `kind_counts`,
which counts provisions, to the per-chunk kind lists. -/
theorem length_filter_kind (k : String) : ∀ xs : List Provision,
    (xs.filter (fun p => p.kind == k)).length = ((xs.map (·.kind)).filter (· == k)).length
  | [] => rfl
  | p :: xs => by
    have ih := length_filter_kind k xs
    cases h : p.kind == k <;> simp [List.map_cons, h, ih]

/-- `all` of a pointwise conjunction is the conjunction of the `all`s. -/
theorem all_and {α : Type} (p q : α → Bool) : ∀ l : List α,
    (l.all fun a => p a && q a) = (l.all p && l.all q)
  | [] => rfl
  | a :: l => by simp [List.all_cons, all_and p q l, Bool.and_assoc, Bool.and_left_comm]

/-- `all` over a product is `all` in either order: lets a no-French-key check be
chunked over the French list rather than decided against all of it at once. -/
theorem all_all_comm {α β : Type} (r : α → β → Bool) (l₁ : List α) (l₂ : List β) :
    l₁.all (fun a => l₂.all (r a)) = l₂.all (fun b => l₁.all (fun a => r a b)) := by
  induction l₁ with
  | nil => simp
  | cons a l₁ ih =>
    simp only [List.all_cons, ih, all_and (r a) (fun b => l₁.all (fun a => r a b)) l₂]

/-- A citation whose designator the census of its own language does not
contain. Recorded with its reason, never given a Code witness; the source
node is checked against the joined catalogue. -/
structure UnresolvedCitation where
  occurrence : String
  source : Nat
  sourceKey : String
  language : Language
  quote : String
  startOffset : Nat
  endOffset : Nat
  form : String
  reason : String
  deriving Repr, DecidableEq

def UnresolvedCitation.check (c : Array Provision) (u : UnresolvedCitation) : Bool :=
  if h : u.source < c.size then
    decide (c[u.source].key = u.sourceKey) && decide (c[u.source].language = u.language)
  else false

/-- The new English term nodes (ids from `base`) that govern no use of this
tranche: the tranche-2 analogue of `unusedTerms`, restricted to the new term
nodes. A new term node with a `.node` site is defined in this tranche. -/
def unusedNewTerms (terms : List DefinedTerm) (uses : List UseSite) (base : Nat) : List Nat :=
  ((withIndex terms base).filter fun (i, t) =>
    t.language == .en && t.site.isNode && !uses.any (·.governing.contains i)).map (·.1)

/-! ## Block access

The kernel evaluates `joined[i]` by walking the joined catalogue one node at a
time, and a certificate that indexes it pays for that walk at every element.
Kept as blocks of 64 nodes, the catalogue is reached by index arithmetic: a
walk of at most 72 blocks, then of at most 64 nodes. `blockGet` is that access,
and `getD_flatMap_eq_blockGet` ties it to the concatenation, so a certificate
may rewrite every `joined[i]` with `joined_get` before the kernel decides. -/

/-- Element `i` of a list of blocks of `n` elements: offset `i % n` of block `i / n`. -/
def blockGet {α : Type} (n : Nat) (blocks : List (List α)) (fallback : α) (i : Nat) : α :=
  (blocks.getD (i / n) []).getD (i % n) fallback

/-- Dropping one block of `n` lowers the block index by one and keeps the offset. -/
theorem div_sub_block (n i : Nat) (hn : 0 < n) (h : n ≤ i) :
    i / n = (i - n) / n + 1 ∧ i % n = (i - n) % n := by
  have h1 : ((i - n) / n) * n + (i - n) % n = i - n := by rw [Nat.mul_comm]; exact Nat.div_add_mod _ _
  have hlt : (i - n) % n < n := Nat.mod_lt _ hn
  have key : (i - n) % n + Nat.succ ((i - n) / n) * n = i := by rw [Nat.succ_mul]; omega
  refine ⟨?_, ?_⟩
  · have e : i / n = ((i - n) % n + Nat.succ ((i - n) / n) * n) / n := by rw [key]
    rw [e, Nat.add_mul_div_right _ _ hn, Nat.div_eq_of_lt hlt]; omega
  · have e : i % n = ((i - n) % n + Nat.succ ((i - n) / n) * n) % n := by rw [key]
    rw [e, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hlt]

/-- `getD` of a concatenation: the first list while the index is inside it. -/
theorem getD_append {α : Type} (d : α) : ∀ (l₁ l₂ : List α) (i : Nat),
    (l₁ ++ l₂).getD i d = if i < l₁.length then l₁.getD i d else l₂.getD (i - l₁.length) d := by
  intro l₁
  induction l₁ with
  | nil => intro l₂ i; simp
  | cons a l₁ ih =>
    intro l₂ i
    cases i with
    | zero => rfl
    | succ i =>
      show (l₁ ++ l₂).getD i d = if i + 1 < (a :: l₁).length then l₁.getD i d
          else l₂.getD (i + 1 - (a :: l₁).length) d
      rw [ih, List.length_cons]
      simp only [Nat.succ_lt_succ_iff, show i + 1 - (l₁.length + 1) = i - l₁.length by omega]

/-- Past its end, `getD` returns the fallback. -/
theorem getD_of_length_le {α : Type} : ∀ (l : List α) (i : Nat) (d : α), l.length ≤ i → l.getD i d = d := by
  intro l
  induction l with
  | nil => intro i d _; rfl
  | cons a l ih =>
    intro i d h
    cases i with
    | zero => simp at h
    | succ i => rw [List.getD_cons_succ, ih i d (by simpa using h)]

/-- A list of blocks in which every block but the last has `n` elements, and the last
at most `n`, is its concatenation element for element. -/
theorem getD_flatMap_eq_blockGet {α : Type} {n : Nat} (hn : 0 < n) (fallback : α) :
    ∀ (blocks : List (List α)) (i : Nat), blocks.Pairwise (fun a _ => a.length = n) →
      blocks.all (fun b => b.length ≤ n) → (blocks.flatMap id).getD i fallback = blockGet n blocks fallback i := by
  intro blocks
  induction blocks with
  | nil => intro i _ _; rfl
  | cons b bs ih =>
    intro i hp hl
    have hbn : b.length ≤ n := of_decide_eq_true (List.all_eq_true.mp hl b (by simp))
    have hl' : bs.all (fun b => b.length ≤ n) = true := List.all_eq_true.mpr fun x hx =>
      of_decide_eq_true (List.all_eq_true.mp hl x (by simp [hx]))
    rw [List.flatMap_cons, getD_append, id_eq, blockGet]
    by_cases hbi : i < b.length
    · have hin : i < n := Nat.lt_of_lt_of_le hbi hbn
      simp only [hbi, ite_true, Nat.div_eq_of_lt hin, Nat.mod_eq_of_lt hin, List.getD_cons_zero]
    · simp only [hbi, ite_false]
      cases bs with
      | nil =>
        by_cases hin : i < n
        · rw [Nat.div_eq_of_lt hin, Nat.mod_eq_of_lt hin, List.getD_cons_zero,
            getD_of_length_le _ _ _ (Nat.le_of_not_lt hbi), List.flatMap_nil]
          exact getD_of_length_le _ _ _ (by simp)
        · have hi : n ≤ i := Nat.le_of_not_lt hin
          rw [(div_sub_block n i hn hi).1, List.getD_cons_succ, List.flatMap_nil]
          exact getD_of_length_le _ _ _ (by simp)
      | cons c cs =>
        have hbe : b.length = n := (List.pairwise_cons.1 hp).1 c (by simp)
        have hnb : n ≤ i := by omega
        rw [hbe, (div_sub_block n i hn hnb).1, (div_sub_block n i hn hnb).2, List.getD_cons_succ]
        exact ih (i - n) (List.pairwise_cons.1 hp).2 hl'

end CanadianLaw.CriminalCode.Tranche2
