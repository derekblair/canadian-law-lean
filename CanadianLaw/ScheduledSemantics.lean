import CanadianLaw.JoinedCorpus

/-!
# Source-linked finite models for closed scheduled documents

Literal source bridges below are kernel checked. The interpretation of English
number words and legislative qualifications is an explicit human transcription.
The 1975 increases are historical amendment directions, not current Senate totals.
-/
namespace CanadianLaw.ScheduledSemantics

set_option maxRecDepth 100000
set_option maxHeartbeats 0

structure SourceFact where
  key : String
  text : String
  status : Status

def sourceFactPresent (fact : SourceFact) : Bool :=
  joinedCorpus.toList.any fun p => p.language == .en && p.key == fact.key &&
    p.text == fact.text && p.status == fact.status

/-- The same retirement clause is checked in the amending instrument and M1's
current host provision; the statuses deliberately distinguish those roles. -/
def retirementClause : String :=
  "A Senator who is summoned to the Senate after the coming into force of this subsection shall, subject to this Act, hold his place in the Senate until he attains the age of seventy-five years."

def retirementSourceFacts : List SourceFact :=
  [{ key := "CA1965/1/quoted/29/2", text := retirementClause, status := .spent },
   { key := "CA1867/29/2", text := retirementClause, status := .inForce }]

def historicalSenateSourceFacts : List SourceFact :=
  [{ key := "CA1975No2/1/a",
     text := "the number of Senators provided for under section 21 of the Constitution Act, 1867, as amended, is increased from one hundred and two to one hundred and four;",
     status := .spent },
   { key := "CA1975No2/1/b",
     text := "the maximum number of Senators is increased from one hundred and ten to one hundred and twelve; and",
     status := .spent }]

theorem retirement_sources_checked :
    retirementSourceFacts.all sourceFactPresent = true := by decide +kernel

theorem historical_senate_sources_checked :
    historicalSenateSourceFacts.all sourceFactPresent = true := by decide +kernel

/-- The age rule is subject to other constitutional requirements and applies
only to Senators summoned after the subsection came into force. Years of age
are an input; this definition does not model birthdays or dates of appointment. -/
def passesRetirementAgeRule (otherRequirementsMet summonedAfterCommencement : Bool)
    (completedYearsOfAge : Nat) : Bool :=
  otherRequirementsMet &&
    (!summonedAfterCommencement || decide (completedYearsOfAge < 75))

/-- A source bridge plus boundary cases preserves both printed qualifications. -/
theorem source_linked_retirement_threshold :
    retirementSourceFacts.all sourceFactPresent = true ∧
    passesRetirementAgeRule true true 74 = true ∧
    passesRetirementAgeRule true true 75 = false ∧
    passesRetirementAgeRule true false 75 = true ∧
    passesRetirementAgeRule false true 74 = false := by
  refine ⟨retirement_sources_checked, ?_⟩
  decide

/-- Both increases in the 1975 instrument were by two. This theorem makes no
assertion that 104 or 112 is a current constitutional total. -/
theorem source_linked_historical_senate_arithmetic :
    historicalSenateSourceFacts.all sourceFactPresent = true ∧
    102 + 2 = (104 : Nat) ∧ 110 + 2 = (112 : Nat) ∧
    112 - 104 = (8 : Nat) := by
  refine ⟨historical_senate_sources_checked, ?_⟩
  decide

end CanadianLaw.ScheduledSemantics
