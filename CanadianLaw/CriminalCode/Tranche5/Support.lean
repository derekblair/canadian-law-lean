import CanadianLaw.CriminalCode.Tranche4.Support

/-!
# Criminal Code tranche-5 support

Hand-written support for the generated tranche-5 modules. Tranche 5 extends the
joined catalogue (tranches 1 to 4, then tranche 5); every earlier certificate
stays valid and is reused, never re-checked. The chunk-composition lemmas
(`all_of_take_drop`, `tail_split`), `length_filter_kind`, `all_and`,
`all_all_comm`, the unresolved-citation record and the block-access lemmas are
tranche 2's, unchanged: they are exported here under the tranche-5 namespace, so
the generated tranche-5 modules name them unqualified exactly as those of
tranches 2 to 4 do. Nothing is re-proved, and no earlier source is touched.
-/

namespace CanadianLaw.CriminalCode.Tranche5

export CanadianLaw.CriminalCode.Tranche2 (
  all_of_take_drop tail_split length_filter_kind all_and all_all_comm
  UnresolvedCitation UnresolvedCitation.check unusedNewTerms
  blockGet div_sub_block getD_append getD_of_length_le getD_flatMap_eq_blockGet)

end CanadianLaw.CriminalCode.Tranche5
