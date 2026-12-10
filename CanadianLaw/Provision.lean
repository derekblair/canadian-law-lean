import Std

namespace CanadianLaw

inductive Act where
  | ca1867 | ca1982 | canadaAct1982
  | manitobaAct1870
  | rupertLandOrder1870
  | britishColumbiaTerms1871
  | ca1871
  | princeEdwardIslandTerms1873
  | parliamentCanadaAct1875
  | adjacentTerritoriesOrder1880
  | ca1886
  | ontarioBoundaryAct1889
  | canadianSpeakerAct1895
  | albertaAct1905
  | saskatchewanAct1905
  | ca1907
  | ca1915
  | ca1930
  | statuteWestminster1931
  | ca1940
  | bna1943
  | bna1946
  | newfoundlandAct1949
  | bna1949No2
  | bna1951
  | bna1952
  | ca1960
  | ca1964
  | ca1965
  | ca1974
  | ca1975No1
  | ca1975No2
  /-- M3: the Criminal Code, R.S.C. 1985, c. C-46 (built in tranches by Part). -/
  | criminalCode
  deriving Repr, DecidableEq, BEq

def Act.tag : Act → String
  | .ca1867 => "CA1867"
  | .ca1982 => "CA1982"
  | .canadaAct1982 => "CanadaAct1982"
  | .manitobaAct1870 => "ManitobaAct1870"
  | .rupertLandOrder1870 => "RupertLandOrder1870"
  | .britishColumbiaTerms1871 => "BritishColumbiaTerms1871"
  | .ca1871 => "CA1871"
  | .princeEdwardIslandTerms1873 => "PrinceEdwardIslandTerms1873"
  | .parliamentCanadaAct1875 => "ParliamentCanadaAct1875"
  | .adjacentTerritoriesOrder1880 => "AdjacentTerritoriesOrder1880"
  | .ca1886 => "CA1886"
  | .ontarioBoundaryAct1889 => "OntarioBoundaryAct1889"
  | .canadianSpeakerAct1895 => "CanadianSpeakerAct1895"
  | .albertaAct1905 => "AlbertaAct1905"
  | .saskatchewanAct1905 => "SaskatchewanAct1905"
  | .ca1907 => "CA1907"
  | .ca1915 => "CA1915"
  | .ca1930 => "CA1930"
  | .statuteWestminster1931 => "StatuteWestminster1931"
  | .ca1940 => "CA1940"
  | .bna1943 => "BNA1943"
  | .bna1946 => "BNA1946"
  | .newfoundlandAct1949 => "NewfoundlandAct1949"
  | .bna1949No2 => "BNA1949No2"
  | .bna1951 => "BNA1951"
  | .bna1952 => "BNA1952"
  | .ca1960 => "CA1960"
  | .ca1964 => "CA1964"
  | .ca1965 => "CA1965"
  | .ca1974 => "CA1974"
  | .ca1975No1 => "CA1975No1"
  | .ca1975No2 => "CA1975No2"
  | .criminalCode => "CriminalCode"

inductive Language where
  | en | fr
  deriving Repr, DecidableEq, BEq

inductive Status where
  | inForce | repealed | spent | notYetInForce
  deriving Repr, DecidableEq, BEq

/-- A source-local node. `inForce` is the consolidation's unmarked default;
legal validity and qualified territorial application are separate questions. -/
structure Provision where
  key : String
  act : Act
  language : Language
  path : List String
  kind : String
  part : String
  marginal : String
  status : Status
  text : String
  sha256 : String
  source : String
  parent : Option String
  territorialQualification : String
  statusBasis : String
  deriving Repr, DecidableEq, BEq

def Provision.coordinate (p : Provision) : Language × String := (p.language, p.key)

def Provision.qualified (p : Provision) : Bool :=
  p.key == p.act.tag ++ "/" ++ String.intercalate "/" p.path

/-- The language-independent structure of a node: identity, numbering, hierarchy
and status. Bilingual correspondence compares shapes; words and marginal notes
are never asserted equal. -/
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

/-- Section 59 is a territorial commencement qualification, not a repeal. -/
def Provision.statusInQuebec (p : Provision) : Status :=
  if p.key == "CA1982/23/1/a" then .notYetInForce else p.status

end CanadianLaw
