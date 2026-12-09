import CanadianLaw.Corpus
import CanadianLaw.Semantics

/-!
# Semantic transcriptions checked against the pinned structural corpus

These equalities compare independently written semantic enumerations with every
matching source child, in source order. They therefore establish completeness as
well as existence, and check the source statuses. They do not prove that a human
subject-matter paraphrase is a judicially correct interpretation.
-/
namespace CanadianLaw.SemanticBridge
open Semantics

set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- All direct children of the requested kind, not a hand-picked witness list. -/
def sourceChildren (language : Language) (parentKey kind : String) : List Provision :=
  corpus.toList.filter fun p =>
    p.language == language && p.parent == some parentKey && p.kind == kind

def sourceChildKeys (language : Language) (parentKey kind : String) : List String :=
  (sourceChildren language parentKey kind).map Provision.key

def sourceClassStatuses (parentKey : String) : List (String × Status) :=
  (sourceChildren .en parentKey "class").map fun p => (p.key, p.status)

/-- The model includes every source class, including repealed class 1. -/
theorem s91_source_classes_match : sourceClassStatuses "CA1867/91" =
    s91Classes.map (fun c => (c.sourceKey, if c.live then .inForce else .repealed)) := by
  decide +kernel

theorem s92_source_classes_match : sourceClassStatuses "CA1867/92" =
    s92Classes.map (fun c => (c.sourceKey, if c.live then .inForce else .repealed)) := by
  decide +kernel

/-- All six s. 92A subsections and all three exclusive-subject paragraphs resolve. -/
theorem s92A_source_enumerations_match :
    sourceChildKeys .en "CA1867/92A" "subsection" = s92ARules.map SubjectMatter.sourceKey ∧
    sourceChildKeys .en "CA1867/92A/1" "paragraph" =
      s92AExclusiveSubjects.map SubjectMatter.sourceKey := by
  decide +kernel

/-- Charter sections are filtered by the actual Act, Part and node kind. -/
def charterSourceSections (language : Language) : List String :=
  (corpus.toList.filter fun p => p.language == language && p.act == .ca1982 &&
    p.part == "I" && p.kind == "section").map Provision.key

theorem charter_source_partition_matches :
    charterSourceSections .en = charterSourceKeys ∧
    charterSourceSections .fr = charterSourceKeys := by
  decide +kernel

/-- Each bilingual subject list is checked against all direct paragraph children. -/
theorem s41_source_subjects_match :
    sourceChildKeys .en "CA1982/41" "paragraph" = s41Subjects.map SubjectMatter.sourceKey ∧
    sourceChildKeys .fr "CA1982/41" "paragraph" = s41Subjects.map SubjectMatter.sourceKey := by
  decide +kernel

theorem s42_source_subjects_match :
    sourceChildKeys .en "CA1982/42/1" "paragraph" = s42Subjects.map SubjectMatter.sourceKey ∧
    sourceChildKeys .fr "CA1982/42/1" "paragraph" = s42Subjects.map SubjectMatter.sourceKey := by
  decide +kernel

/-- Rules used by the arithmetic and temporal models, not otherwise enumerated
    as a list of semantic subject matters. Every entry is an explicit source key. -/
def semanticRuleKeys : List String :=
  ["CA1867/21", "CA1867/22", "CA1867/37", "CA1867/51A", "CA1867/91",
   "CA1982/4/1", "CA1982/4/2", "CA1982/33/1", "CA1982/33/2",
   "CA1982/33/3", "CA1982/33/4", "CA1982/33/5", "CA1982/38/1",
   "CA1982/38/1/a", "CA1982/38/1/b", "CA1982/38/2", "CA1982/38/3",
   "CA1982/38/4", "CA1982/42/2", "CA1982/47/1"]

def liveEnglishSourceKeys : List String :=
  (corpus.toList.filter fun p => p.language == .en && p.status == .inForce).map Provision.key

/-- The time/threshold/senate models point to existing, marked-live source nodes. -/
theorem semantic_rules_have_live_sources :
    semanticRuleKeys.all (fun key => liveEnglishSourceKeys.contains key) = true := by
  decide +kernel

end CanadianLaw.SemanticBridge
