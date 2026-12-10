import CanadianLaw.Provision
import CanadianLaw.Reference

/-!
# Criminal Code (M3) support

Hand-written types and lemmas shared by the generated Criminal Code modules.
Generated modules carry only data and kernel-checked certificates; the
statements that turn certificates into propositions live here, once.
-/

namespace CanadianLaw.CriminalCode

/-- Consolidation status at census level. `placeholder` is the editorial
"[No sections …]" entry: a label under which no enacted unit exists. -/
inductive CensusStatus where
  | inForce | repealed | placeholder
  deriving Repr, DecidableEq, BEq

/-- One Body section of the pinned consolidation: its language-neutral label
component (e.g. `"3.01"`, `"157+158"`), its level-1 division (`"ShortTitle"`,
`"Interpretation"`, `"I"`, `"II.1"`, …) and its consolidation status. -/
structure CensusSection where
  label : String
  division : String
  status : CensusStatus
  deriving Repr, DecidableEq, BEq

/-- A tranche of the M3 build plan: consecutive level-1 divisions of the Code. -/
structure Tranche where
  number : Nat
  divisions : List String
  deriving Repr, DecidableEq, BEq

/-- The census view of a section node (tranche nodes carry only in-force or
repealed status; that restriction is proved separately). -/
def sectionView (p : Provision) : CensusSection :=
  ⟨String.intercalate "/" p.path, p.part, if p.status == .repealed then .repealed else .inForce⟩

/-- Collapse runs of equal consecutive entries (division order of a section list). -/
def collapseRuns : List String → List String
  | [] => []
  | [a] => [a]
  | a :: b :: rest => if a == b then collapseRuns (b :: rest) else a :: collapseRuns (b :: rest)

/-- Bool check of one index certificate entry: `some j` must point at a
related element of `ys`; `none` must satisfy the stated exception. -/
def witnessed {α β : Type} (ys : List β) (rel : α → β → Bool) (exc : α → Bool)
    (e : α × Option Nat) : Bool :=
  match e.2 with
  | some j => match ys[j]? with
    | some y => rel e.1 y
    | none => false
  | none => exc e.1

/-- An index certificate checked by the kernel yields, for every element, either
a related witness or the exception. -/
theorem exists_of_witnessed {α β : Type} {xs : List α} {ys : List β} {cert : List (Option Nat)}
    {rel : α → β → Bool} {exc : α → Bool}
    (hlen : xs.length = cert.length)
    (h : (xs.zip cert).all (witnessed ys rel exc) = true) :
    ∀ x ∈ xs, (∃ y ∈ ys, rel x y = true) ∨ exc x = true := by
  intro x hx
  obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem hx
  have hc : i < cert.length := hlen ▸ hi
  have hz : i < (xs.zip cert).length := by
    rw [List.length_zip]; exact Nat.lt_min.mpr ⟨hi, hc⟩
  have hmem : (xs[i], cert[i]) ∈ xs.zip cert := by
    have e : (xs.zip cert)[i] = (xs[i], cert[i]) := List.getElem_zip
    exact e ▸ List.getElem_mem hz
  have hcheck := List.all_eq_true.mp h _ hmem
  unfold witnessed at hcheck
  split at hcheck
  · split at hcheck
    · rename_i y hy
      exact Or.inl ⟨y, List.mem_of_getElem? hy, hcheck⟩
    · contradiction
  · exact Or.inr hcheck

/-! ## Citation edges -/

/-- One extracted citation edge between two nodes of a catalogue (same language).
A list or range yields several edges sharing `occurrence`. `source` and `target`
are positions in the catalogue; `check` verifies them, and `toResolved` turns a
checked record into the M1 `ResolvedReference`, so every Criminal Code edge is
the same proof-carrying object as an M1 or M2 edge. -/
structure EdgeRecord where
  occurrence : String
  source : Nat
  sourceKey : String
  language : Language
  target : Nat
  targetKey : String
  targetStatus : Status
  quote : String
  startOffset : Nat
  endOffset : Nat
  form : String
  deriving Repr, DecidableEq

def EdgeRecord.check (c : Array Provision) (r : EdgeRecord) : Bool :=
  if hs : r.source < c.size then
    if ht : r.target < c.size then
      decide (c[r.source].key = r.sourceKey) && decide (c[r.source].language = r.language) &&
      decide (c[r.target].key = r.targetKey) && decide (c[r.target].language = r.language) &&
      decide (c[r.target].status = r.targetStatus) &&
      decide (c[r.target].territorialQualification = "")
    else false
  else false

/-- A checked record is a resolved reference: no existence assumption is made. -/
def EdgeRecord.toResolved (c : Array Provision) (r : EdgeRecord) (h : r.check c = true) :
    ResolvedReference c :=
  if hs : r.source < c.size then
    if ht : r.target < c.size then
      have e : ((((c[r.source].key = r.sourceKey ∧ c[r.source].language = r.language) ∧
          c[r.target].key = r.targetKey) ∧ c[r.target].language = r.language) ∧
          c[r.target].status = r.targetStatus) ∧ c[r.target].territorialQualification = "" := by
        simpa only [EdgeRecord.check, hs, ht, dite_true, Bool.and_eq_true, decide_eq_true_eq] using h
      { occurrence := r.occurrence, source := ⟨r.source, hs⟩, target := ⟨r.target, ht⟩,
        sourceKey := r.sourceKey, sourceLanguage := r.language, targetKey := r.targetKey,
        targetLanguage := r.language, targetStatus := r.targetStatus,
        targetTerritorialQualification := "", quote := r.quote, startOffset := r.startOffset,
        endOffset := r.endOffset, form := r.form,
        source_key_checked := e.1.1.1.1.1, source_language_checked := e.1.1.1.1.2,
        target_key_checked := e.1.1.1.2, target_language_checked := e.1.1.2,
        target_status_checked := e.1.2, target_qualification_checked := e.2 }
    else False.elim (by simp [EdgeRecord.check, hs, ht] at h)
  else False.elim (by simp [EdgeRecord.check, hs] at h)

/-- Every edge of a kernel-checked list, as `ResolvedReference` values. -/
def resolveAll (c : Array Provision) (edges : List EdgeRecord)
    (h : edges.all (·.check c) = true) : List (ResolvedReference c) :=
  edges.attach.map fun ⟨r, hr⟩ => r.toResolved c (List.all_eq_true.mp h r hr)

theorem resolveAll_length (c : Array Provision) (edges : List EdgeRecord)
    (h : edges.all (·.check c) = true) : (resolveAll c edges h).length = edges.length := by
  simp [resolveAll]

/-- A labelled unit of the whole-Code census (section label, unit path, kind, status). -/
structure CensusUnit where
  sectionLabel : String
  path : String
  kind : String
  status : CensusStatus
  deriving Repr, DecidableEq, BEq

/-- A typed forward reference: a citation in a tranche-1 node whose target lies in a
later tranche. It resolves when that tranche is built; until then it is checked
against the whole-Code census of the same language. `kind` is `"part"`, `"form"`,
`"section"` or a unit kind; `address` is the Part, Form number, section label or
unit path; `witness` indexes the matching census row. -/
structure ForwardEdge where
  occurrence : String
  source : Nat
  sourceKey : String
  language : Language
  kind : String
  sectionLabel : String
  address : String
  division : String
  tranche : Nat
  status : CensusStatus
  witness : Nat
  sectionWitness : Nat
  quote : String
  startOffset : Nat
  endOffset : Nat
  form : String
  deriving Repr, DecidableEq

/-- The tranche that builds a division. -/
def trancheOf (plan : List Tranche) (division : String) : Option Nat :=
  (plan.find? (·.divisions.contains division)).map (·.number)

/-- The census half of a forward edge: its target row exists with the recorded
division, kind and status, and the division belongs to a later tranche. -/
def ForwardEdge.targetCheck (plan : List Tranche) (sections : List CensusSection)
    (units : List CensusUnit) (forms : List (String × CensusStatus)) (e : ForwardEdge) : Bool :=
  decide (trancheOf plan e.division = some e.tranche) && decide (1 < e.tranche) &&
  if e.kind == "part" then
    decide (e.address = e.division) &&
    decide ((plan.flatMap (·.divisions))[e.witness]? = some e.address)
  else if e.kind == "form" then
    decide (e.division = "XXVIII") && decide (forms[e.witness]? = some (e.address, e.status))
  else if e.kind == "section" then
    decide (e.sectionLabel = e.address) &&
    decide (sections[e.witness]? = some ⟨e.address, e.division, e.status⟩)
  else
    decide (units[e.witness]? = some ⟨e.sectionLabel, e.address, e.kind, e.status⟩) &&
    decide ((sections[e.sectionWitness]?).map (fun s => (s.label, s.division)) =
      some (e.sectionLabel, e.division))

/-- The source half of a forward edge: the citing node exists at the recorded position. -/
def ForwardEdge.sourceCheck (c : Array Provision) (e : ForwardEdge) : Bool :=
  if hs : e.source < c.size then
    decide (c[e.source].key = e.sourceKey) && decide (c[e.source].language = e.language)
  else false

theorem ForwardEdge.later_of_targetCheck {plan : List Tranche} {sections : List CensusSection}
    {units : List CensusUnit} {forms : List (String × CensusStatus)} {e : ForwardEdge}
    (h : e.targetCheck plan sections units forms = true) :
    trancheOf plan e.division = some e.tranche ∧ 1 < e.tranche := by
  simp only [ForwardEdge.targetCheck, Bool.and_eq_true, decide_eq_true_eq] at h
  exact h.1

end CanadianLaw.CriminalCode
