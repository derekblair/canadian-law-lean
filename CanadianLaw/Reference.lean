import CanadianLaw.Provision

namespace CanadianLaw

/-- An extracted occurrence-target edge with a kernel-checked source and target.
Ranges produce several edges sharing one occurrence id. -/
structure ResolvedReference (catalogue : Array Provision) where
  occurrence : String
  source : Fin catalogue.size
  target : Fin catalogue.size
  sourceKey : String
  sourceLanguage : Language
  targetKey : String
  targetLanguage : Language
  targetStatus : Status
  targetTerritorialQualification : String
  quote : String
  startOffset : Nat
  endOffset : Nat
  form : String
  source_key_checked : (catalogue[source]).key = sourceKey
  source_language_checked : (catalogue[source]).language = sourceLanguage
  target_key_checked : (catalogue[target]).key = targetKey
  target_language_checked : (catalogue[target]).language = targetLanguage
  target_status_checked : (catalogue[target]).status = targetStatus
  target_qualification_checked : (catalogue[target]).territorialQualification = targetTerritorialQualification

/-- No existence assumption is required: each resolved edge supplies its witness. -/
theorem ResolvedReference.resolves {catalogue : Array Provision}
    (r : ResolvedReference catalogue) :
    ∃ i : Fin catalogue.size, (catalogue[i]).key = r.targetKey ∧
      (catalogue[i]).language = r.targetLanguage ∧ (catalogue[i]).status = r.targetStatus :=
  ⟨r.target, r.target_key_checked, r.target_language_checked, r.target_status_checked⟩

/-- A status label is linked to the target's actual recorded territorial qualification. -/
theorem ResolvedReference.resolvesQualified {catalogue : Array Provision}
    (r : ResolvedReference catalogue) :
    ∃ i : Fin catalogue.size, (catalogue[i]).key = r.targetKey ∧
      (catalogue[i]).language = r.targetLanguage ∧ (catalogue[i]).status = r.targetStatus ∧
      (catalogue[i]).territorialQualification = r.targetTerritorialQualification :=
  ⟨r.target, r.target_key_checked, r.target_language_checked, r.target_status_checked,
    r.target_qualification_checked⟩

inductive ExternalKind where
  | statute | proclamation | scheduledDocument | scheduledProvision
  | namedEnactment | constitutionalCollection | genericLegislation
  | outOfScopeStatute | outOfScopeProvision | historicalOutOfScopeProvision
  | historicalOutOfScopeProvisions | pendingScheduledDocument | pendingScheduledDocuments
  | foreignConstitutionalDocuments
  | genericConstitutionalCompetence | mixedConstitutionalStatutes
  deriving Repr, DecidableEq, BEq

/-- An external mention is intentionally not given a fabricated corpus witness. -/
structure ExternalReference where
  occurrence : String
  sourceKey : String
  language : Language
  quote : String
  startOffset : Nat
  endOffset : Nat
  kind : ExternalKind
  sourceType : String
  targetLabel : String
  deriving Repr

end CanadianLaw
