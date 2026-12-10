#!/usr/bin/env python3
"""Render reviewed reference occurrences as proof-carrying Lean edges."""
from pathlib import Path
import json
import sys
from generate_lean import q

ROOT=Path(__file__).resolve().parents[1]


def main():
    corpus=json.loads((ROOT/'data/corpus.json').read_text())
    joined = '--joined' in sys.argv[1:]
    if joined: corpus += json.loads((ROOT/'data/m2-corpus.json').read_text())
    refs=json.loads((ROOT/('data/m2-references.json' if joined else 'data/references.json')).read_text())
    catalogue = 'joinedCorpus' if joined else 'corpus'
    module = 'JoinedCorpus' if joined else 'Corpus'
    chunk_module = 'JoinedReferenceData' if joined else 'ReferenceData'
    output_module = 'JoinedReferences' if joined else 'References'
    name_prefix = 'joined_' if joined else ''
    internal_array = 'joinedInternalReferences' if joined else 'internalReferences'
    external_array = 'joinedExternalReferences' if joined else 'externalReferences'
    lookup={(r['language'],r['key']):i for i,r in enumerate(corpus)}
    header=['-- Generated from the reviewed, pinned reference inventory.',
           f'import CanadianLaw.{module}','import CanadianLaw.Reference','',
           'set_option maxRecDepth 100000','set_option maxHeartbeats 0','',
           'namespace CanadianLaw','']
    lines=[]
    chunks=[]
    names=[]
    for r in refs['internal']:
        si=lookup[r['language'],r['source_key']]
        assert corpus[si]['text'][r['start']:r['end']]==r['quote']
        for n,(target,lang,status) in enumerate(zip(r['target_keys'],r['target_languages'],r['target_statuses'])):
            ti=lookup[lang,target]
            assert corpus[ti]['status']==status
            name=f'{name_prefix}ref_{r["id"]}_{n}'
            names.append(name)
            fields=[f'occurrence := {q(r["id"])}', f'source := ⟨{si}, by decide⟩',f'target := ⟨{ti}, by decide⟩',
                    f'sourceKey := {q(r["source_key"])}',f'sourceLanguage := .{r["language"]}',
                    f'targetKey := {q(target)}',f'targetLanguage := .{lang}',f'targetStatus := .{status}',
                    f'targetTerritorialQualification := {q(corpus[ti]["territorialQualification"])}',
                    f'quote := {q(r["quote"])}',f'startOffset := {r["start"]}',f'endOffset := {r["end"]}',f'form := {q(r["form"])}']
            fields += [field+' := rfl' for field in ['source_key_checked','source_language_checked','target_key_checked','target_language_checked','target_status_checked','target_qualification_checked']]
            lines += [f'def {name} : ResolvedReference {catalogue} := {{','  '+',\n  '.join(fields),' }','']
            if len(names)%64==0:
                chunks.append(lines);lines=[]
    if lines:chunks.append(lines)
    folder=ROOT/'CanadianLaw'/chunk_module;folder.mkdir(exist_ok=True)
    for i,chunk in enumerate(chunks):
        (folder/f'Chunk{i:02d}.lean').write_text('\n'.join(header+chunk+['end CanadianLaw','']))
    lines=[f'import CanadianLaw.{chunk_module}.Chunk{i:02d}' for i in range(len(chunks))]
    lines+=['','set_option maxRecDepth 100000','set_option maxHeartbeats 0','','namespace CanadianLaw','']
    lines += [f'def {internal_array} : Array (ResolvedReference {catalogue}) := ([', '  '+', '.join(names),f'] : List (ResolvedReference {catalogue})).toArray','',
              f'theorem {name_prefix}resolved_edge_count : {internal_array}.size = {len(names)} := by decide',
              f'theorem {name_prefix}every_internal_reference_resolves (r : ResolvedReference {catalogue}) (_h : r ∈ {internal_array}.toList) :',
              f'    ∃ i : Fin {catalogue}.size, ({catalogue}[i]).key = r.targetKey ∧',
              f'      ({catalogue}[i]).language = r.targetLanguage ∧ ({catalogue}[i]).status = r.targetStatus := r.resolves','']
    if joined:
        lines += ['theorem joined_references_preserve_territorial_qualification (r : ResolvedReference joinedCorpus)',
                  '    (_h : r ∈ joinedInternalReferences.toList) :',
                  '    ∃ i : Fin joinedCorpus.size, (joinedCorpus[i]).key = r.targetKey ∧',
                  '      (joinedCorpus[i]).language = r.targetLanguage ∧ (joinedCorpus[i]).status = r.targetStatus ∧',
                  '      (joinedCorpus[i]).territorialQualification = r.targetTerritorialQualification := r.resolvesQualified', '']
    lines += [f'def {external_array} : Array ExternalReference := ([']
    external=[]
    for r in refs['external']:
        kind={'statute':'statute','proclamation':'proclamation','scheduledDocument':'scheduledDocument',
              'scheduledDocuments':'scheduledDocument','constitutionalCollection':'constitutionalCollection',
              'scheduledProvision':'scheduledProvision','namedEnactment':'namedEnactment',
              'genericLegislation':'genericLegislation',
              **{k:k for k in ['outOfScopeStatute','outOfScopeProvision','historicalOutOfScopeProvision',
                  'historicalOutOfScopeProvisions','pendingScheduledDocument','pendingScheduledDocuments',
                  'foreignConstitutionalDocuments','genericConstitutionalCompetence',
                  'mixedConstitutionalStatutes']}}[r['kind']]
        external.append('  { '+', '.join([f'occurrence := {q(r["id"])}',f'sourceKey := {q(r["source_key"])}',
               f'language := .{r["language"]}',f'quote := {q(r["quote"])}',f'startOffset := {r["start"]}',
               f'endOffset := {r["end"]}',f'kind := .{kind}',f'sourceType := {q(r["kind"])}',f'targetLabel := {q(r["target_label"])}'])+' }')
    lines += [',\n'.join(external),'] : List ExternalReference).toArray','',f'theorem {name_prefix}external_reference_count : {external_array}.size = {len(external)} := by decide','',
              'end CanadianLaw','']
    (ROOT/'CanadianLaw'/f'{output_module}.lean').write_text('\n'.join(lines))
    print('Generated',len(names),'checked edges and',len(external),'external references.')


if __name__=='__main__': main()
