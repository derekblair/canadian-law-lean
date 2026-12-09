import Std

/-!
# Stated constitutional rules and arithmetic

Source: the Department of Justice office consolidation pinned in `sources/`.
These are explicit transcriptions and small mathematical models, not a judicial
interpretation of legislative competence. The source-key fields allow a separate
bridge to check that each transcription names a provision in the structural corpus.
Time comparisons below use a caller-supplied calendar-anniversary function, rather
than incorrectly treating five calendar years as a constant number of days.
-/
namespace CanadianLaw.Semantics

inductive S91Class where
  | c1 | c1A | c2 | c2A | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10
  | c11 | c12 | c13 | c14 | c15 | c16 | c17 | c18 | c19 | c20
  | c21 | c22 | c23 | c24 | c25 | c26 | c27 | c28 | c29
  deriving DecidableEq, Repr

open S91Class in
def s91Classes : List S91Class :=
  [c1, c1A, c2, c2A, c3, c4, c5, c6, c7, c8, c9, c10,
   c11, c12, c13, c14, c15, c16, c17, c18, c19, c20,
   c21, c22, c23, c24, c25, c26, c27, c28, c29]

def S91Class.label : S91Class → String
  | .c1 => "1" | .c1A => "1A" | .c2 => "2" | .c2A => "2A"
  | .c3 => "3" | .c4 => "4" | .c5 => "5" | .c6 => "6"
  | .c7 => "7" | .c8 => "8" | .c9 => "9" | .c10 => "10"
  | .c11 => "11" | .c12 => "12" | .c13 => "13" | .c14 => "14"
  | .c15 => "15" | .c16 => "16" | .c17 => "17" | .c18 => "18"
  | .c19 => "19" | .c20 => "20" | .c21 => "21" | .c22 => "22"
  | .c23 => "23" | .c24 => "24" | .c25 => "25" | .c26 => "26"
  | .c27 => "27" | .c28 => "28" | .c29 => "29"

/-- Short subject descriptions; the pinned source text remains authoritative. -/
def S91Class.subject : S91Class → String
  | .c1 => "Repealed"
  | .c1A => "Public debt and property"
  | .c2 => "Regulation of trade and commerce"
  | .c2A => "Unemployment insurance"
  | .c3 => "Raising money by any mode or system of taxation"
  | .c4 => "Borrowing money on the public credit"
  | .c5 => "Postal service"
  | .c6 => "Census and statistics"
  | .c7 => "Militia, military and naval service, and defence"
  | .c8 => "Salaries and allowances of officers of the Government of Canada"
  | .c9 => "Beacons, buoys, lighthouses, and Sable Island"
  | .c10 => "Navigation and shipping"
  | .c11 => "Quarantine and marine hospitals"
  | .c12 => "Sea coast and inland fisheries"
  | .c13 => "Ferries between provinces or between a province and any British or foreign country"
  | .c14 => "Currency and coinage"
  | .c15 => "Banking, incorporation of banks, and issue of paper money"
  | .c16 => "Savings banks"
  | .c17 => "Weights and measures"
  | .c18 => "Bills of exchange and promissory notes"
  | .c19 => "Interest"
  | .c20 => "Legal tender"
  | .c21 => "Bankruptcy and insolvency"
  | .c22 => "Patents of invention and discovery"
  | .c23 => "Copyrights"
  | .c24 => "Indians, and lands reserved for the Indians"
  | .c25 => "Naturalization and aliens"
  | .c26 => "Marriage and divorce"
  | .c27 => "Criminal law except constitution of criminal courts, including criminal procedure"
  | .c28 => "Establishment, maintenance, and management of penitentiaries"
  | .c29 => "Subjects expressly excepted from provincial classes in this Act"

def S91Class.live (c : S91Class) : Bool := c != .c1

def S91Class.sourceKey (c : S91Class) : String := "CA1867/91/" ++ c.label

theorem s91_classes_complete (c : S91Class) : c ∈ s91Classes := by
  cases c <;> decide

theorem s91_class_counts : s91Classes.length = 31 ∧
    (s91Classes.filter S91Class.live).length = 30 ∧
    (s91Classes.filter (fun c => !c.live)) = [.c1] := by decide

theorem s91_classes_distinct : s91Classes.Nodup := by decide

/-- The introductory residual head is an element, separate from numbered classes. -/
inductive S91Head where
  | residualPeaceOrderGoodGovernment
  | enumerated (subject : S91Class)
  deriving DecidableEq, Repr

def s91Heads : List S91Head :=
  .residualPeaceOrderGoodGovernment :: s91Classes.map .enumerated

def S91Head.live : S91Head → Bool
  | .residualPeaceOrderGoodGovernment => true
  | .enumerated c => c.live

def s91ResidualScope (assignedExclusivelyToProvincialLegislatures : Bool) : Prop :=
  assignedExclusivelyToProvincialLegislatures = false

theorem s91_heads_complete (h : S91Head) : h ∈ s91Heads := by
  cases h with
  | residualPeaceOrderGoodGovernment => simp [s91Heads]
  | enumerated c =>
    simp only [s91Heads, List.mem_cons, List.mem_map]
    exact Or.inr ⟨c, s91_classes_complete c, rfl⟩

theorem s91_residual_included :
    S91Head.residualPeaceOrderGoodGovernment ∈ s91Heads ∧ s91Heads.length = 32 := by
  decide

theorem s91_live_heads_include_residual :
    (s91Heads.filter S91Head.live).length = 31 ∧
    S91Head.residualPeaceOrderGoodGovernment ∈ s91Heads.filter S91Head.live := by decide

inductive S92Class where
  | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8
  | c9 | c10 | c11 | c12 | c13 | c14 | c15 | c16
  deriving DecidableEq, Repr

open S92Class in
def s92Classes : List S92Class :=
  [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]

def S92Class.label : S92Class → String
  | .c1 => "1" | .c2 => "2" | .c3 => "3" | .c4 => "4"
  | .c5 => "5" | .c6 => "6" | .c7 => "7" | .c8 => "8"
  | .c9 => "9" | .c10 => "10" | .c11 => "11" | .c12 => "12"
  | .c13 => "13" | .c14 => "14" | .c15 => "15" | .c16 => "16"

def S92Class.subject : S92Class → String
  | .c1 => "Repealed"
  | .c2 => "Direct provincial taxation for provincial revenue"
  | .c3 => "Borrowing on the sole credit of the province"
  | .c4 => "Provincial offices and officers"
  | .c5 => "Provincial public lands, timber and wood"
  | .c6 => "Public and reformatory prisons in the province"
  | .c7 => "Provincial hospitals, asylums, charities and eleemosynary institutions other than marine hospitals"
  | .c8 => "Municipal institutions in the province"
  | .c9 => "Licences for provincial, local or municipal revenue"
  | .c10 => "Local works and undertakings subject to exceptions (a), (b), (c)"
  | .c11 => "Incorporation of companies with provincial objects"
  | .c12 => "Solemnization of marriage in the province"
  | .c13 => "Property and civil rights in the province"
  | .c14 => "Administration of justice, provincial courts and civil procedure"
  | .c15 => "Punishment for enforcing provincial laws within these classes"
  | .c16 => "Generally matters of a merely local or private nature in the province"

def S92Class.live (c : S92Class) : Bool := c != .c1

def S92Class.sourceKey (c : S92Class) : String := "CA1867/92/" ++ c.label

theorem s92_classes_complete (c : S92Class) : c ∈ s92Classes := by
  cases c <;> decide

theorem s92_class_counts : s92Classes.length = 16 ∧
    (s92Classes.filter S92Class.live).length = 15 ∧
    (s92Classes.filter (fun c => !c.live)) = [.c1] := by decide

theorem s92_classes_distinct : s92Classes.Nodup := by decide

structure SubjectMatter where
  sourceKey : String
  description : String
  deriving DecidableEq, Repr

/-- All three paragraphs of s. 92A(1); qualifications remain in descriptions. -/
def s92AExclusiveSubjects : List SubjectMatter := [
  ⟨"CA1867/92A/1/a", "Exploration for non-renewable natural resources in the province"⟩,
  ⟨"CA1867/92A/1/b", "Development, conservation and management of non-renewable and forestry resources in the province, including primary-production rates"⟩,
  ⟨"CA1867/92A/1/c", "Development, conservation and management of provincial sites and facilities for generation and production of electrical energy"⟩]

/-- All six subsections, including restrictions and preserved powers. -/
def s92ARules : List SubjectMatter := [
  ⟨"CA1867/92A/1", "Exclusive provincial subjects in paragraphs (a)-(c)"⟩,
  ⟨"CA1867/92A/2", "Specified resource and energy exports to another part of Canada; no discrimination in prices or supplies"⟩,
  ⟨"CA1867/92A/3", "Federal authority preserved; federal law prevails to extent of conflict in subsection (2) matters"⟩,
  ⟨"CA1867/92A/4", "Resource and energy taxation; no differential taxation of exported and non-exported production"⟩,
  ⟨"CA1867/92A/5", "Primary production has the meaning assigned by the Sixth Schedule"⟩,
  ⟨"CA1867/92A/6", "Subsections (1)-(5) do not derogate from pre-existing provincial powers or rights"⟩]

theorem s92A_subjects_complete : s92AExclusiveSubjects.map SubjectMatter.sourceKey =
    ["CA1867/92A/1/a", "CA1867/92A/1/b", "CA1867/92A/1/c"] ∧
    s92ARules.map SubjectMatter.sourceKey =
    ["CA1867/92A/1", "CA1867/92A/2", "CA1867/92A/3",
     "CA1867/92A/4", "CA1867/92A/5", "CA1867/92A/6"] := by decide

/-- Scope is a caller's legal classification of the resource/energy production. -/
def s92AExportPermitted (inListedProductionScope exportToAnotherPartOfCanada
    discriminatesInPrice discriminatesInSupply : Bool) : Prop :=
  inListedProductionScope = true ∧ exportToAnotherPartOfCanada = true ∧
  discriminatesInPrice = false ∧ discriminatesInSupply = false

theorem s92A_export_nondiscrimination (scope domestic price supply : Bool)
    (h : s92AExportPermitted scope domestic price supply) :
    price = false ∧ supply = false := h.2.2

def s92ATaxPermitted (inListedResourceOrEnergyScope differentiatesExportedProduction : Bool) : Prop :=
  inListedResourceOrEnergyScope = true ∧ differentiatesExportedProduction = false

theorem s92A_tax_nondiscrimination (scope differential : Bool)
    (h : s92ATaxPermitted scope differential) : differential = false := h.2

inductive ConflictOutcome where
  | bothLaws | federalToExtentOfConflict
  deriving DecidableEq, Repr

/-- Both laws are assumed to concern s. 92A(2) matters; only conflict is abstracted. -/
def s92AConflictOutcome (conflict : Bool) : ConflictOutcome :=
  if conflict then .federalToExtentOfConflict else .bothLaws

theorem s92A_federal_priority : s92AConflictOutcome true = .federalToExtentOfConflict := rfl

inductive CharterHeading where
  | guarantee | fundamentalFreedoms | democraticRights | mobilityRights
  | legalRights | equalityRights | officialLanguages | minorityLanguageEducation
  | enforcement | general | application | citation
  deriving DecidableEq, Repr

def charterHeadings : List CharterHeading :=
  [.guarantee, .fundamentalFreedoms, .democraticRights, .mobilityRights,
   .legalRights, .equalityRights, .officialLanguages, .minorityLanguageEducation,
   .enforcement, .general, .application, .citation]

/-- All are subdivisions of CA1982 Part I; section 16.1 is retained. -/
def CharterHeading.sections : CharterHeading → List String
  | .guarantee => ["1"]
  | .fundamentalFreedoms => ["2"]
  | .democraticRights => ["3", "4", "5"]
  | .mobilityRights => ["6"]
  | .legalRights => ["7", "8", "9", "10", "11", "12", "13", "14"]
  | .equalityRights => ["15"]
  | .officialLanguages => ["16", "16.1", "17", "18", "19", "20", "21", "22"]
  | .minorityLanguageEducation => ["23"]
  | .enforcement => ["24"]
  | .general => ["25", "26", "27", "28", "29", "30", "31"]
  | .application => ["32", "33"]
  | .citation => ["34"]

def charterSections : List String := charterHeadings.flatMap CharterHeading.sections

def charterSourceKeys : List String := charterSections.map ("CA1982/" ++ ·)

theorem charter_heading_enumeration (h : CharterHeading) : h ∈ charterHeadings := by
  cases h <;> decide

theorem charter_section_enumeration : charterSections =
    ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14",
     "15", "16", "16.1", "17", "18", "19", "20", "21", "22", "23", "24", "25",
     "26", "27", "28", "29", "30", "31", "32", "33", "34"] := by decide

theorem charter_section_partition : charterSections.length = 35 ∧ charterSections.Nodup := by
  decide

def s41Subjects : List SubjectMatter := [
  ⟨"CA1982/41/a", "Office of the Queen, Governor General and provincial Lieutenant Governor"⟩,
  ⟨"CA1982/41/b", "Provincial Commons floor tied to Senate entitlement when Part V came into force"⟩,
  ⟨"CA1982/41/c", "Use of English or French, subject to section 43"⟩,
  ⟨"CA1982/41/d", "Composition of the Supreme Court of Canada"⟩,
  ⟨"CA1982/41/e", "Amendment to Part V"⟩]

def s42Subjects : List SubjectMatter := [
  ⟨"CA1982/42/1/a", "Constitutional principle of proportionate provincial representation in the Commons"⟩,
  ⟨"CA1982/42/1/b", "Powers of Senate and method of selecting Senators"⟩,
  ⟨"CA1982/42/1/c", "Provincial Senate representation and Senators' residence qualifications"⟩,
  ⟨"CA1982/42/1/d", "Supreme Court of Canada, subject to paragraph 41(d)"⟩,
  ⟨"CA1982/42/1/e", "Extension of existing provinces into territories"⟩,
  ⟨"CA1982/42/1/f", "Establishment of new provinces notwithstanding other law or practice"⟩]

theorem s41_subjects_complete : s41Subjects.map SubjectMatter.sourceKey =
    ["CA1982/41/a", "CA1982/41/b", "CA1982/41/c",
     "CA1982/41/d", "CA1982/41/e"] := by decide

theorem s42_subjects_complete : s42Subjects.map SubjectMatter.sourceKey =
    ["CA1982/42/1/a", "CA1982/42/1/b", "CA1982/42/1/c",
     "CA1982/42/1/d", "CA1982/42/1/e", "CA1982/42/1/f"] := by decide

/-- The ten provinces used to specialize the two-thirds threshold to seven. -/
inductive Province where
  | alberta | britishColumbia | manitoba | newBrunswick | newfoundlandAndLabrador
  | novaScotia | ontario | princeEdwardIsland | quebec | saskatchewan
  deriving DecidableEq, Repr

def provinces : List Province :=
  [.alberta, .britishColumbia, .manitoba, .newBrunswick, .newfoundlandAndLabrador,
   .novaScotia, .ontario, .princeEdwardIsland, .quebec, .saskatchewan]

theorem provinces_complete (p : Province) : p ∈ provinces := by cases p <;> decide

theorem provinces_ten_distinct : provinces.length = 10 ∧ provinces.Nodup := by decide

/-- Explicit latest-general-census parameter; no population figures are embedded. -/
structure Census where
  population : Province → Nat
  positiveTotal : 0 < (provinces.map population).sum

def Census.total (c : Census) : Nat := (provinces.map c.population).sum

def assentingProvinces (assent : Province → Bool) : List Province := provinces.filter assent

def representedPopulation (c : Census) (assent : Province → Bool) : Nat :=
  ((assentingProvinces assent).map c.population).sum

/-- Exact integer cross-multiplication of the two-thirds and one-half thresholds. -/
def s38ProvincialThreshold (c : Census) (assent : Province → Bool) : Prop :=
  2 * provinces.length ≤ 3 * (assentingProvinces assent).length ∧
  c.total ≤ 2 * representedPopulation c assent

theorem s38_seven_province_threshold (c : Census) (assent : Province → Bool) :
    s38ProvincialThreshold c assent ↔
    7 ≤ (assentingProvinces assent).length ∧ c.total ≤ 2 * representedPopulation c assent := by
  unfold s38ProvincialThreshold
  have hn : provinces.length = 10 := rfl
  rw [hn]
  omega

/-- The threshold cannot count a province twice. -/
theorem s38_assent_count_bounded (assent : Province → Bool) :
    (assentingProvinces assent).length ≤ 10 := by
  exact List.length_filter_le assent provinces

/-- Authorization under the literal s. 38(1) route; s. 47 is a distinct route.
    Other conditions (including ss. 38(2)-(4), 39 and proclamation) are not
    asserted to follow from this predicate. -/
def s38ResolutionAuthorization (c : Census) (assent : Province → Bool)
    (senateResolution commonsResolution : Bool) : Prop :=
  senateResolution = true ∧ commonsResolution = true ∧ s38ProvincialThreshold c assent

theorem s38_resolution_requirements (c : Census) (assent : Province → Bool)
    (senate commons : Bool) (h : s38ResolutionAuthorization c assent senate commons) :
    senate = true ∧ commons = true ∧ 7 ≤ (assentingProvinces assent).length ∧
      c.total ≤ 2 * representedPopulation c assent :=
  ⟨h.1, h.2.1, (s38_seven_province_threshold c assent).mp h.2.2⟩

/-- A separate condition from s. 38(3): effective dissent prevents application
    until a subsequent majority resolution revokes dissent and authorizes it. -/
def s38AppliesInDissentingProvince (majorityDissentBeforeProclamation
    laterMajorityRevokesAndAuthorizes : Bool) : Prop :=
  majorityDissentBeforeProclamation = false ∨ laterMajorityRevokesAndAuthorizes = true

theorem s38_unrevoked_dissent : ¬s38AppliesInDissentingProvince true false := by
  simp [s38AppliesInDissentingProvince]

/-- An ordered date coordinate and its calendar-specific n-year anniversary.
    The caller supplies calendar arithmetic; the statutory model chooses n = 5.
    Anniversary dates must preserve zero and strictly increase with the year count. -/
structure Calendar where
  anniversary : Nat → Nat → Nat
  zero : ∀ date, anniversary date 0 = date
  strictlyIncreasing : ∀ date a b, a < b → anniversary date a < anniversary date b

def Calendar.fifthAnniversary (calendar : Calendar) (date : Nat) : Nat :=
  calendar.anniversary date 5

theorem five_year_anniversary_is_later (calendar : Calendar) (date : Nat) :
    date < calendar.fifthAnniversary date := by
  have h := calendar.strictlyIncreasing date 0 5 (by decide)
  simpa [Calendar.fifthAnniversary, calendar.zero] using h

inductive DeclarationIssuer where
  | parliament
  | provincialLegislature (province : Province)
  deriving DecidableEq, Repr

structure Declaration where
  issuer : DeclarationIssuer
  commencement : Nat
  earlierExpiry : Option Nat
  expressInAct : Bool
  targetSection : Nat
  deriving DecidableEq, Repr

/-- s. 33 only permits s. 2 and ss. 7–15. -/
def s33EligibleTarget (number : Nat) : Prop := number = 2 ∨ (7 ≤ number ∧ number ≤ 15)

def Declaration.valid (d : Declaration) : Prop :=
  d.expressInAct = true ∧ s33EligibleTarget d.targetSection

/-- Any purported later expiry cannot extend the fifth-anniversary cap. -/
def Declaration.expiry (calendar : Calendar) (d : Declaration) : Nat :=
  match d.earlierExpiry with
  | none => calendar.fifthAnniversary d.commencement
  | some specified => min specified (calendar.fifthAnniversary d.commencement)

def Declaration.inEffect (calendar : Calendar) (d : Declaration) (date : Nat) : Prop :=
  d.valid ∧ d.commencement ≤ date ∧ date < d.expiry calendar

theorem s33_expiry_at_most_five_years (calendar : Calendar) (d : Declaration) :
    d.expiry calendar ≤ calendar.fifthAnniversary d.commencement := by
  cases h : d.earlierExpiry with
  | none => simp [Declaration.expiry, h]
  | some specified =>
    simp only [Declaration.expiry, h]
    exact Nat.min_le_right _ _

theorem s33_expired_at_fifth_anniversary (calendar : Calendar) (d : Declaration)
    (date : Nat) (hdate : calendar.fifthAnniversary d.commencement ≤ date) :
    ¬ d.inEffect calendar date := by
  intro h
  have hcap := s33_expiry_at_most_five_years calendar d
  have hend := h.2.2
  omega

theorem s33_express_declaration_required (calendar : Calendar) (d : Declaration) (date : Nat)
    (h : d.inEffect calendar date) : d.expressInAct = true := h.1.1

theorem s33_target_restriction (calendar : Calendar) (d : Declaration) (date : Nat)
    (h : d.inEffect calendar date) : d.targetSection = 2 ∨
      (7 ≤ d.targetSection ∧ d.targetSection ≤ 15) := h.1.2

/-- Re-enactment is itself an express declaration with a new commencement and
    optional earlier expiry; the same expiry rule applies, as required by (5). -/
def Declaration.reenact (d : Declaration) (newCommencement : Nat)
    (newEarlierExpiry : Option Nat) (expressAgain : Bool) : Declaration :=
  { d with commencement := newCommencement, earlierExpiry := newEarlierExpiry,
           expressInAct := expressAgain }

theorem s33_reenactment_same_limit (calendar : Calendar) (d : Declaration)
    (start : Nat) (earlier : Option Nat) (expressAgain : Bool) :
    (d.reenact start earlier expressAgain).expiry calendar ≤ calendar.fifthAnniversary start :=
  s33_expiry_at_most_five_years calendar (d.reenact start earlier expressAgain)

theorem s33_reenactment_must_be_express (calendar : Calendar) (d : Declaration)
    (start date : Nat) (earlier : Option Nat) :
    ¬(d.reenact start earlier false).inEffect calendar date := by
  intro h
  have he := h.1.1
  simp [Declaration.reenact] at he

theorem s33_earlier_expiry_honoured (calendar : Calendar) (d : Declaration) (specified : Nat)
    (hexp : d.earlierExpiry = some specified)
    (hearlier : specified ≤ calendar.fifthAnniversary d.commencement) :
    d.expiry calendar = specified := by
  simp [Declaration.expiry, hexp, Nat.min_eq_left hearlier]

/-- Real or apprehended war, invasion, or insurrection, and the recorded vote. -/
structure ContinuationCircumstances where
  realOrApprehendedWarInvasionOrInsurrection : Bool
  authorizedByParliamentOrLegislature : Bool
  members : Nat
  positiveMembers : 0 < members
  opposingVotes : Nat
  votesBounded : opposingVotes ≤ members

def ContinuationCircumstances.permitsExtension (c : ContinuationCircumstances) : Prop :=
  c.realOrApprehendedWarInvasionOrInsurrection = true ∧
  c.authorizedByParliamentOrLegislature = true ∧ 3 * c.opposingVotes ≤ c.members

/-- Five years is an ordinary maximum; s. 4(2) is expressly retained. -/
def s4DurationPermitted (calendar : Calendar) (returnOfWrits endOfTerm : Nat)
    (circumstances : ContinuationCircumstances) : Prop :=
  endOfTerm ≤ calendar.fifthAnniversary returnOfWrits ∨ circumstances.permitsExtension

theorem s4_ordinary_five_year_maximum (calendar : Calendar) (writs termEnd : Nat)
    (c : ContinuationCircumstances) (h : s4DurationPermitted calendar writs termEnd c)
    (noException : ¬c.permitsExtension) : termEnd ≤ calendar.fifthAnniversary writs := by
  cases h with
  | inl ordinary => exact ordinary
  | inr exceptional => exact False.elim (noException exceptional)

theorem s4_more_than_one_third_blocks_extension (c : ContinuationCircumstances)
    (opposition : c.members < 3 * c.opposingVotes) : ¬c.permitsExtension := by
  intro h
  have hvote := h.2.2
  omega

theorem s4_exception_retained (calendar : Calendar) (writs termEnd : Nat)
    (c : ContinuationCircumstances) (h : c.permitsExtension) :
    s4DurationPermitted calendar writs termEnd c := Or.inr h

structure SenateAllocation where
  jurisdiction : String
  seats : Nat
  deriving DecidableEq, Repr

/-- Ordinary s. 22 distribution; the Act separately permits additional senators. -/
def senateDistribution : List SenateAllocation := [
  ⟨"Ontario", 24⟩, ⟨"Quebec", 24⟩, ⟨"Nova Scotia", 10⟩, ⟨"New Brunswick", 10⟩,
  ⟨"Prince Edward Island", 4⟩, ⟨"Manitoba", 6⟩, ⟨"British Columbia", 6⟩,
  ⟨"Saskatchewan", 6⟩, ⟨"Alberta", 6⟩, ⟨"Newfoundland", 6⟩,
  ⟨"Yukon", 1⟩, ⟨"Northwest Territories", 1⟩, ⟨"Nunavut", 1⟩]

def s21StatedSenateTotal : Nat := 105

theorem s22_senate_distribution_total :
    (senateDistribution.map SenateAllocation.seats).sum = s21StatedSenateTotal := by decide

theorem s22_divisions_equal : 10 + 10 + 4 = (24 : Nat) ∧
    6 + 6 + 6 + 6 = (24 : Nat) ∧ 4 * 24 + 6 + 1 + 1 + 1 = s21StatedSenateTotal := by decide

/-- The s. 37 consolidation's own figures, preserved without correction.
    This is not a statement of today's electoral allocation. See FAULTS F001. -/
def s37ConsolidatedCommonsAllocations : List Nat :=
  [106, 75, 11, 10, 14, 36, 4, 28, 14, 7, 1, 2, 1]

def s37ConsolidatedStatedTotal : Nat := 308

theorem s37_consolidation_arithmetic_discrepancy :
    s37ConsolidatedCommonsAllocations.sum = 309 ∧
    s37ConsolidatedCommonsAllocations.sum ≠ s37ConsolidatedStatedTotal := by decide

/-- Entitlement constraint, not an assertion about filled seats or vacancies. -/
def s51ACommonsFloor (commonsEntitlement senateRepresentation : Nat) : Prop :=
  senateRepresentation ≤ commonsEntitlement

/-- The smallest adjustment satisfying both an initial allocation and s. 51A. -/
def applyCommonsFloor (initialAllocation senateRepresentation : Nat) : Nat :=
  max initialAllocation senateRepresentation

theorem s51A_floor_satisfied (initial senate : Nat) :
    s51ACommonsFloor (applyCommonsFloor initial senate) senate := Nat.le_max_right _ _

theorem s51A_floor_minimal (initial senate result : Nat) (hi : initial ≤ result)
    (hs : s51ACommonsFloor result senate) : applyCommonsFloor initial senate ≤ result :=
  Nat.max_le.mpr ⟨hi, hs⟩

end CanadianLaw.Semantics
