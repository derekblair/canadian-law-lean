#!/usr/bin/env python3
"""Render reviewed reference occurrences as proof-carrying Lean edges."""
from pathlib import Path
import json
from generate_lean import q

ROOT=Path(__file__).resolve().parents[1]


def main():
    corpus=json.loads((ROOT/'data/corpus.json').read_text())
    refs=json.loads((ROOT/'data/references.json').read_text())
    lookup={(r['language'],r['key']):i for i,r in enumerate(corpus)}
    header=['-- Generated from the reviewed, pinned reference inventory.',
           'import CanadianLaw.Corpus','import CanadianLaw.Reference','',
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
            name=f'ref_{r["id"]}_{n}'
            names.append(name)
            fields=[f'occurrence := {q(r["id"])}', f'source := ⟨{si}, by decide⟩',f'target := ⟨{ti}, by decide⟩',
                    f'sourceKey := {q(r["source_key"])}',f'sourceLanguage := .{r["language"]}',
                    f'targetKey := {q(target)}',f'targetLanguage := .{lang}',f'targetStatus := .{status}',
                    f'quote := {q(r["quote"])}',f'startOffset := {r["start"]}',f'endOffset := {r["end"]}',f'form := {q(r["form"])}']
            fields += [field+' := rfl' for field in ['source_key_checked','source_language_checked','target_key_checked','target_language_checked','target_status_checked']]
            lines += [f'def {name} : ResolvedReference corpus := {{','  '+',\n  '.join(fields),' }','']
            if len(names)%64==0:
                chunks.append(lines);lines=[]
    if lines:chunks.append(lines)
    folder=ROOT/'CanadianLaw/ReferenceData';folder.mkdir(exist_ok=True)
    for i,chunk in enumerate(chunks):
        (folder/f'Chunk{i:02d}.lean').write_text('\n'.join(header+chunk+['end CanadianLaw','']))
    lines=[f'import CanadianLaw.ReferenceData.Chunk{i:02d}' for i in range(len(chunks))]
    lines+=['','set_option maxRecDepth 100000','set_option maxHeartbeats 0','','namespace CanadianLaw','']
    lines += ['def internalReferences : Array (ResolvedReference corpus) := ([', '  '+', '.join(names),'] : List (ResolvedReference corpus)).toArray','',
              f'theorem resolved_edge_count : internalReferences.size = {len(names)} := by decide',
              'theorem every_internal_reference_resolves (r : ResolvedReference corpus) (_h : r ∈ internalReferences.toList) :',
              '    ∃ i : Fin corpus.size, (corpus[i]).key = r.targetKey ∧',
              '      (corpus[i]).language = r.targetLanguage ∧ (corpus[i]).status = r.targetStatus := r.resolves','']
    lines += ['def externalReferences : Array ExternalReference := ([']
    external=[]
    for r in refs['external']:
        kind={'statute':'statute','proclamation':'proclamation','scheduledDocument':'scheduledDocument',
              'scheduledDocuments':'scheduledDocument','constitutionalCollection':'constitutionalCollection',
              'scheduledProvision':'scheduledProvision','namedEnactment':'namedEnactment',
              'genericLegislation':'genericLegislation'}[r['kind']]
        external.append('  { '+', '.join([f'occurrence := {q(r["id"])}',f'sourceKey := {q(r["source_key"])}',
               f'language := .{r["language"]}',f'quote := {q(r["quote"])}',f'startOffset := {r["start"]}',
               f'endOffset := {r["end"]}',f'kind := .{kind}',f'sourceType := {q(r["kind"])}',f'targetLabel := {q(r["target_label"])}'])+' }')
    lines += [',\n'.join(external),'] : List ExternalReference).toArray','',f'theorem external_reference_count : externalReferences.size = {len(external)} := by decide','',
              'end CanadianLaw','']
    (ROOT/'CanadianLaw/References.lean').write_text('\n'.join(lines))
    print('Generated',len(names),'checked edges and',len(external),'external references.')


if __name__=='__main__': main()
