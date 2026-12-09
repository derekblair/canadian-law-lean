import Std

namespace CanadianLaw

inductive Act where
  | ca1867 | ca1982 | canadaAct1982
  deriving Repr, DecidableEq, BEq

def Act.tag : Act → String
  | .ca1867 => "CA1867"
  | .ca1982 => "CA1982"
  | .canadaAct1982 => "CanadaAct1982"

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

/-- Section 59 is a territorial commencement qualification, not a repeal. -/
def Provision.statusInQuebec (p : Provision) : Status :=
  if p.key == "CA1982/23/1/a" then .notYetInForce else p.status

end CanadianLaw
