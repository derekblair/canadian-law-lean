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

end CanadianLaw.CriminalCode.Tranche2