import CanadianLaw.References

namespace CanadianLaw
open Generated

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def bilingualEnglish : Array Provision :=
  (canadaAct1982EN.toList ++ ca1982EN.toList).toArray

def bilingualFrench : Array Provision :=
  (canadaAct1982FR.toList ++ ca1982FR.toList).toArray

theorem bilingual_sizes : bilingualEnglish.size = 230 ∧ bilingualFrench.size = 230 := by decide

abbrev BilingualIndex := Fin 230

def englishProvision (i : BilingualIndex) : Provision :=
  bilingualEnglish[i.val]'(by simpa only [bilingual_sizes.1] using i.isLt)

def frenchProvision (i : BilingualIndex) : Provision :=
  bilingualFrench[i.val]'(by simpa only [bilingual_sizes.2] using i.isLt)

/-- Source order is preserved, so the correspondence is the index identity. -/
def toFrench (i : BilingualIndex) : BilingualIndex := i
def toEnglish (i : BilingualIndex) : BilingualIndex := i

theorem bilingual_bijection :
    (∀ i, toEnglish (toFrench i) = i) ∧ (∀ i, toFrench (toEnglish i) = i) :=
  ⟨fun _ => rfl, fun _ => rfl⟩

structure ProvisionShape where
  key : String
  act : Act
  path : List String
  part : String
  kind : String
  status : Status
  parent : Option String
  deriving DecidableEq, BEq

def Provision.shape (p : Provision) : ProvisionShape :=
  ⟨p.key, p.act, p.path, p.part, p.kind, p.status, p.parent⟩

/-- All provisions, not merely sections, preserve identity, numbering, hierarchy
and status. Different words and marginal notes are not asserted equal. -/
theorem bilingual_numbering_parts_status :
    ∀ i : BilingualIndex, (englishProvision i).shape = (frenchProvision (toFrench i)).shape := by
  decide +kernel

/-- A compact projection of the actual proof-carrying reference inventory. -/
def referenceEdges : List (Language × String × String) :=
  internalReferences.toList.map fun r => (r.sourceLanguage, r.sourceKey, r.targetKey)

def outgoingTargets (language : Language) (key : String) : List String :=
  (referenceEdges.filter fun e => e.1 == language && e.2.1 == key).map fun e => e.2.2

def sameTargetSet (key : String) : Bool :=
  let en := outgoingTargets .en key
  let fr := outgoingTargets .fr key
  en.all fr.contains && fr.all en.contains

/-- Literal graph exceptions are preserved; they are not semantic inequivalence
claims. The English Canada Act 3 mentions Schedule B; French 43 names itself. -/
def graphExceptions : List String := ["CanadaAct1982/3", "CA1982/43"]

theorem bilingual_reference_comparison :
    (bilingualEnglish.toList.map Provision.key).all
      (fun key => sameTargetSet key == !graphExceptions.contains key) = true := by
  decide +kernel

theorem literal_graphs_are_not_identical :
    sameTargetSet "CanadaAct1982/3" = false ∧ sameTargetSet "CA1982/43" = false := by
  decide +kernel

end CanadianLaw
