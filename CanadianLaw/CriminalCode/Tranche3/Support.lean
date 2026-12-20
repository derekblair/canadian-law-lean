import CanadianLaw.CriminalCode.Tranche2.Support

/-!
# Criminal Code tranche-3 support

Hand-written support for the generated tranche-3 modules. Tranche 3 extends the
joined catalogue (tranches 1 and 2, then tranche 3); every earlier certificate
stays valid and is reused, never re-checked. The chunk-composition lemmas
(`all_of_take_drop`, `tail_split`), `length_filter_kind`, `all_and`,
`all_all_comm`, the unresolved-citation record and the block-access lemmas are
tranche 2's, unchanged: they are exported here under the tranche-3 namespace, so
the generated tranche-3 modules name them unqualified exactly as tranche 2's
modules do. Nothing is re-proved, and no tranche-2 source is touched.
-/

namespace CanadianLaw.CriminalCode.Tranche3

export CanadianLaw.CriminalCode.Tranche2 (
  all_of_take_drop tail_split length_filter_kind all_and all_all_comm
  UnresolvedCitation UnresolvedCitation.check unusedNewTerms
  blockGet div_sub_block getD_append getD_of_length_le getD_flatMap_eq_blockGet)

end CanadianLaw.CriminalCode.Tranche3
