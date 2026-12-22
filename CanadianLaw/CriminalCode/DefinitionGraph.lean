import CanadianLaw.CriminalCode.Support

/-!
# Criminal Code definition graph: vocabulary and resolution rule

A `DefinedTerm` is a term node: one term of one definition, in one language. Its
`scope` is what the definition's lead-in states ("In this Act", "In this Part",
"For the purposes of this section and sections 27.1, 76 and 77"), parsed into
roots. Its site is either a tranche-1 corpus node or a census definition unit of
a later tranche.

A `UseSite` is one occurrence of a term-node surface form in the English text of
a tranche-1 provision. It records the term nodes that govern it. For every use
the kernel recomputes that set from the scopes and from the corpus node's path
and Part, or from the units an explicit pointer cites. Finding the occurrences is
textual and is the generator's job. Whether an occurrence carries the defined
sense ("unless the context otherwise requires") is interpretation and is not
decided here.
-/

namespace CanadianLaw.CriminalCode

/-- Where a definition's stated scope reaches: the whole Act, one Part, or one
unit and everything under it. -/
inductive ScopeRoot where
  | act
  | part (division : String)
  | unit (path : List String)
  deriving Repr, DecidableEq, BEq

/-- A definition unit of a later tranche, as the census of the pinned
consolidation records it. -/
structure CensusDefinition where
  sectionLabel : String
  path : List String
  status : CensusStatus
  terms : List String
  deriving Repr, DecidableEq, BEq

/-- Where a term node's definition sits. -/
inductive TermSite where
  /-- A tranche-1 corpus node, by position and key. -/
  | node (index : Nat) (key : String)
  /-- A census definition unit of a later tranche: its row in the census
  definition table, its section's census row, and that section's division and
  tranche. -/
  | census (row sectionWitness : Nat) (division : String) (tranche : Nat)
  deriving Repr, DecidableEq, BEq

def TermSite.isNode : TermSite → Bool
  | .node .. => true
  | .census .. => false

/-- A term node. -/
structure DefinedTerm where
  language : Language
  term : String
  sitePath : List String
  site : TermSite
  repealed : Bool
  scope : List ScopeRoot
  /-- Surface forms (positions in the surface table) searched in the English
  text. French term nodes search none. -/
  surfaces : List Nat
  /-- The definition applies only under a stated condition, which is not
  evaluated. -/
  conditional : Bool
  /-- The term node whose meaning this definition adopts ("has the same meaning
  as in subsection 467.1(1)"). -/
  incorporates : Option Nat
  deriving Repr, DecidableEq, BEq

/-- The site is real. A node site is a corpus node of the term's language with
the recorded key, path and repeal state. A census site is a census definition
unit of the term's language that defines the term, in a section whose division
belongs to a later tranche. -/
def DefinedTerm.siteCheck (c : Array Provision) (plan : List Tranche)
    (sections : Language → List CensusSection) (definitions : Language → List CensusDefinition)
    (t : DefinedTerm) : Bool :=
  match t.site with
  | .node i key =>
    if h : i < c.size then
      decide (c[i].key = key) && decide (c[i].language = t.language) &&
        decide (c[i].path = t.sitePath) && ((c[i].status == .repealed) == t.repealed)
    else false
  | .census row sectionWitness division tranche =>
    match (definitions t.language)[row]?, (sections t.language)[sectionWitness]? with
    | some d, some s =>
      decide (d.path = t.sitePath) && d.terms.contains t.term &&
        ((d.status == .repealed) == t.repealed) &&
        decide (s.label = d.sectionLabel) && decide (s.division = division) &&
        decide (trancheOf plan division = some tranche) && decide (1 < tranche)
    | _, _ => false

/-- Whether a term node's stated scope contains a provision. -/
def DefinedTerm.covers (t : DefinedTerm) (p : Provision) : Bool :=
  t.scope.any fun
    | .act => true
    | .part d => p.part == d
    | .unit u => u.isPrefixOf p.path

/-- A stated scope short of the whole Act. -/
def DefinedTerm.isLocal (t : DefinedTerm) : Bool :=
  !t.scope.isEmpty && t.scope.all (· != .act)

/-- Elements paired with their positions, counting from `n`. -/
def withIndex : List α → Nat → List (Nat × α)
  | [], _ => []
  | a :: as, n => (n, a) :: withIndex as (n + 1)

/-- The resolution rule for a use without an explicit pointer. It returns the
term nodes of the use's surface whose stated scope contains the provision. A
narrower scope displaces an Act-wide one. -/
def scopeGoverning (terms : List DefinedTerm) (surface : Nat) (p : Provision) : List Nat :=
  let covering := (withIndex terms 0).filter fun (_, t) => t.surfaces.contains surface && t.covers p
  let narrow := covering.filter (·.2.isLocal)
  (if narrow.isEmpty then covering else narrow).map (·.1)

/-- The rule for a use carrying an explicit pointer. It returns the term nodes of
the use's surface whose definition is a cited unit, lies inside one ("the
definition peace officer in section 2"), or contains one ("paragraph (a) of the
definition …"). -/
def pointedGoverning (terms : List DefinedTerm) (surface : Nat) (targets : List (List String)) :
    List Nat :=
  ((withIndex terms 0).filter fun (_, t) => t.surfaces.contains surface &&
    targets.any fun a => t.sitePath.isPrefixOf a || a.isPrefixOf t.sitePath).map (·.1)

/-- How a use is resolved. -/
inductive UseMode where
  /-- By stated scope. -/
  | scope
  /-- Named inside a definition citation ("paragraph (a) of the definition
  Attorney General in section 2"). -/
  | mention
  /-- Followed by a pointer ("within the meaning of subsection 25.1(1)"). -/
  | pointer
  /-- Followed by a pointer to another instrument; no Code definition governs. -/
  | external
  deriving Repr, DecidableEq, BEq

/-- One occurrence of a term-node surface in the English text of a tranche-1
provision. -/
structure UseSite where
  id : Nat
  source : Nat
  sourceKey : String
  surface : Nat
  startOffset : Nat
  endOffset : Nat
  mode : UseMode
  /-- The units an explicit pointer cites. -/
  targets : List (List String)
  governing : List Nat
  /-- The use lies inside the definition of a term node governing it. -/
  selfUse : Bool
  deriving Repr, DecidableEq, BEq

/-- The recorded resolution is the rule's. The citing node exists, is English
and has the recorded key. The governing set is recomputed by `scopeGoverning`
or `pointedGoverning`, and is empty for an external pointer. The self-use flag
is recomputed from the governing definitions' paths. -/
def UseSite.check (c : Array Provision) (terms : List DefinedTerm) (u : UseSite) : Bool :=
  if h : u.source < c.size then
    decide (c[u.source].key = u.sourceKey) && decide (c[u.source].language = .en) &&
      (match u.mode with
        | .scope => u.governing == scopeGoverning terms u.surface c[u.source]
        | .mention | .pointer =>
          !u.targets.isEmpty && u.governing == pointedGoverning terms u.surface u.targets
        | .external => u.governing.isEmpty) &&
      (u.selfUse == u.governing.any fun i => (terms[i]?).any (·.sitePath.isPrefixOf c[u.source].path))
  else false

/-- The meaning a governing term node carries: the term node it adopts, or
itself. -/
def meaningOf (terms : List DefinedTerm) (i : Nat) : Nat :=
  ((terms[i]?).bind (·.incorporates)).getD i

/-- Governed by term nodes of more than one meaning. -/
def UseSite.ambiguous (terms : List DefinedTerm) (u : UseSite) : Bool :=
  (u.governing.map (meaningOf terms)).eraseDups.length > 1

/-- Governed only by definitions whose stated condition is not evaluated. -/
def UseSite.conditional (terms : List DefinedTerm) (u : UseSite) : Bool :=
  !u.governing.isEmpty && u.governing.all fun i => (terms[i]?).any (·.conditional)

/-- Governed by a definition the consolidation prints as repealed. The rule reads
the scope a definition states, not its status, so such a use is listed and is not
resolved again. -/
def UseSite.repealedGoverning (terms : List DefinedTerm) (u : UseSite) : Bool :=
  u.governing.any fun i => (terms[i]?).any (·.repealed)

/-- A scope-resolved use that no definition's stated scope reaches. -/
def UseSite.ungoverned (u : UseSite) : Bool :=
  u.mode == .scope && u.governing.isEmpty

/-- English term nodes located in tranche 1 that govern no use. -/
def unusedTerms (terms : List DefinedTerm) (uses : List UseSite) : List Nat :=
  ((withIndex terms 0).filter fun (i, t) =>
    t.language == .en && t.site.isNode && !uses.any (·.governing.contains i)).map (·.1)

/-- An incorporation link names a term node of the same language, located
elsewhere. -/
def DefinedTerm.incorporationCheck (terms : List DefinedTerm) (t : DefinedTerm) : Bool :=
  match t.incorporates with
  | none => true
  | some j => (terms[j]?).any fun s => s.language == t.language && s.sitePath != t.sitePath

end CanadianLaw.CriminalCode
