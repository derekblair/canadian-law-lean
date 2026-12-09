import CanadianLaw.Constitution1867
import CanadianLaw.Constitution1982
import CanadianLaw.CanadaAct1982

namespace CanadianLaw
open Generated

def corpus : Array Provision := (ca1867EN.toList ++ canadaAct1982EN.toList ++ ca1982EN.toList ++ canadaAct1982FR.toList ++ ca1982FR.toList).toArray

set_option maxRecDepth 100000
set_option maxHeartbeats 0

theorem corpus_size : corpus.size = 889 := by decide
theorem all_keys_qualified : corpus.toList.all Provision.qualified = true := by decide +kernel

def coordinates : Array (Language × String) := (corpus.toList.map Provision.coordinate).toArray

theorem coordinate_count : coordinates.size = corpus.size := by simp [coordinates]

end CanadianLaw
