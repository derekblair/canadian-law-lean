#!/usr/bin/env python3
"""Keep publication counts and the complete nine-document verdict table in sync."""
from collections import Counter
from pathlib import Path
import json
import re

from scheduled_packages import BASE_STAGE, FOLLOWUP_ITEMS, package_owners

ROOT = Path(__file__).resolve().parents[1]
# The original M2 closures are fixed history; the paper's scope table states them.
ORIGINAL_M2_CLOSED = (20, 198)


def tex(value):
    return str(value).replace('\\', r'\textbackslash{}').replace('&', r'\&').replace('_', r'\_').replace('%', r'\%')


def main():
    inventory = json.loads((ROOT / 'data/m2-inventory.json').read_text())
    refs = json.loads((ROOT / 'data/m2-references.json').read_text())['counts']
    mentions = json.loads((ROOT / 'data/m2b/mention-dispositions.json').read_text())['counts']
    nodes = json.loads((ROOT / 'data/m2-corpus.json').read_text())
    counts = inventory['counts']
    status = Counter(p['status'] for p in nodes)
    language = Counter(p['language'] for p in nodes)
    pending = [d for d in inventory['documents'] if d['closure_state'] == 'pending']
    theorem = 'section52_ab_exact_closed_subset_coverage' if pending else 'section52_ab_full_document_coverage'
    owners = package_owners()
    closed_by, nodes_by = Counter(), Counter()
    for d in inventory['documents']:
        if d['closure_state'] == 'closed' and d['schedule_item'] in owners:
            closed_by[owners[d['schedule_item']]] += 1
            nodes_by[owners[d['schedule_item']]] += d['counts']['nodes']
    assert (closed_by[BASE_STAGE], nodes_by[BASE_STAGE]) == ORIGINAL_M2_CLOSED, (closed_by, nodes_by)
    assert sum(closed_by.values()) == counts['additional_closed_documents'] and sum(nodes_by.values()) == len(nodes)
    fault_text = (ROOT / 'FAULTS.md').read_text()
    faults = len(re.findall(r'^## (?:F\d{3}|M2-[\w-]+|M2B-[\w-]+|M2C-[\w-]+|M2E-[\w-]+)', fault_text, re.M))
    macros = dict(
        AddedDocuments=counts['additional_closed_documents'], PendingDocuments=len(pending),
        IncludedDocuments=counts['included_document_identities'], ScheduledNodes=len(nodes),
        JoinedNodes=counts['joined_nodes'], ClosedScheduledDocuments=1 + counts['additional_closed_documents'],
        FollowupClosed=closed_by['m2b'], FollowupNodes=nodes_by['m2b'],
        ContinuityClosed=closed_by['m2e'], ContinuityNodes=nodes_by['m2e'],
        ScheduledEnglish=language['en'], ScheduledFrench=language['fr'],
        ScheduledInForce=status['inForce'], ScheduledRepealed=status['repealed'], ScheduledSpent=status['spent'],
        JoinedOccurrences=refs['joined_occurrences'], JoinedEdges=refs['joined_edges'],
        PromotedOccurrences=refs['promoted_m1_occurrences'], NewOccurrences=refs['new_occurrences'],
        NewEdges=refs['new_edges'], ExternalOccurrences=refs['external_occurrences'],
        PendingMentions=refs['pending_document_mentions'], BaselineResolved=mentions.get('resolved', 0),
        BaselineFaults=mentions.get('fault-reported', 0),
        SourceFiles=len(json.loads((ROOT / 'sources/MANIFEST.json').read_text())['sources']),
        NamedTheorems=len(json.loads((ROOT / 'verification/theorems.json').read_text())),
        CatalogueFaults=faults, FollowupFaults=len(re.findall(r'^## M2B-[\w-]+', fault_text, re.M)),
        ManitobaFaults=len(re.findall(r'^## M2C-[\w-]+', fault_text, re.M)),
        ContinuityFaults=len(re.findall(r'^## M2E-[\w-]+', fault_text, re.M)),
    )
    lines = ['% Generated offline by tools/m2b_report.py.']
    lines += ['\\newcommand{\\' + name + '}{' + f'{value:,}' + '}' for name, value in macros.items()]
    lines += [r'\newcommand{\CoverageTheorem}{\texttt{' + tex(theorem) + '}}']
    if pending:
        claim = 'The coverage theorem establishes the exact declared closed subset; full section 52(2)(b) coverage is not claimed.'
        pending_text = 'The remaining pending entries are ' + '; '.join(
            f"row {d['schedule_item']}, {d['column_iii_new_name'] or d['act']}" for d in pending) + '. Exact missing links are recorded per document in the inventory. Pending means no provision nodes are admitted, not zero legal provisions.'
    else:
        claim = 'The coverage theorem establishes full scheduled-document identity coverage for section 52(2)(a) and (b). It does not prove exhaustive legal transcription or correctness of the external source-chain audit.'
        pending_text = 'No scheduled document identities remain pending. Every closed source decision retains its provenance and editorial qualifications.'
    lines += [r'\newcommand{\CoverageClaim}{' + tex(claim) + '}',
              r'\newcommand{\PendingNarrative}{' + tex(pending_text) + '}', '']
    (ROOT / 'paper/m2b-statistics.tex').write_text('\n'.join(lines))
    lines = ['# M2b document coverage and retained mentions', '', claim, '',
             f'Headline theorem: `CanadianLaw.ScheduledCoverage.{theorem}`.', '',
             '| Row | Scheduled document | Verdict | EN / FR nodes | In force / repealed / spent |',
             '|---:|---|---|---|---|']
    for d in inventory['documents']:
        if d['schedule_item'] not in FOLLOWUP_ITEMS:
            continue
        c = d['counts']
        lang = ' / '.join(str(c['by_language'].get(l, 0)) for l in ['en', 'fr']) if c else 'Pending'
        stat = ' / '.join(str(c['by_status'].get(s, 0)) for s in ['inForce', 'repealed', 'spent']) if c else 'Pending'
        lines.append(f"| {d['schedule_item']} | {d['column_iii_new_name']} | {d['closure_state']} | {lang} | {stat} |")
    lines += ['', f"Joined corpus: {counts['joined_nodes']:,} nodes, {refs['joined_occurrences']:,} reference occurrences, {refs['joined_edges']:,} checked target edges.",
              f"All 53 retained M2 mentions: {mentions.get('resolved', 0)} resolved, {mentions.get('fault-reported', 0)} individually fault-reported; see `M2B-MENTION-REVIEW.md`.", '',
              'Status labels remain source-specific editorial classifications. An unrepealed historical instrument clause is not necessarily a current executable rule.', '',
              'Source decisions and exact missing links: [inventory](PIN-MANIFEST-M2.md). Author-team reviews: '
              '[Prairies](M2B-PRAIRIES-SOURCE-REVIEW.md), [union Orders](M2B-UNION-ORDERS-SOURCE-REVIEW.md), '
              '[boundary, resources and Newfoundland](M2B-BOUNDARY-RESOURCES-NEWFOUNDLAND-SOURCE-REVIEW.md), '
              '[integration](M2B-INTEGRATION-REVIEW.md).', '']
    (ROOT / 'M2B-COVERAGE.md').write_text('\n'.join(lines))
    print('M2b publication counts:', macros)


if __name__ == '__main__':
    main()
