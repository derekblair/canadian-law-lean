import CanadianLaw.Corpus

namespace CanadianLaw

/-- The Charter is Part I of the 1982 Act, not a fourth Act namespace. -/
def charter (language : Language) : List Provision :=
  corpus.toList.filter fun p => p.act == .ca1982 && p.language == language && p.part == "I"

def charterSections (language : Language) : List Provision :=
  (charter language).filter fun p => p.kind == "section"

set_option maxRecDepth 100000
set_option maxHeartbeats 0

theorem charter_has_35_sections :
    (charterSections .en).length = 35 ∧ (charterSections .fr).length = 35 := by
  decide +kernel

theorem quebec_commencement_is_qualified (p : Provision)
    (h : p.key = "CA1982/23/1/a") : p.statusInQuebec = .notYetInForce := by
  simp [Provision.statusInQuebec, h]

end CanadianLaw
