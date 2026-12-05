#!/usr/bin/env python3
"""EGCRS local controller. Claude supplies judgments; this module never calls an LLM.

Python 3.10+, jsonschema 4.18+. No network access, subprocesses, eval, or package
installation. A filesystem seal detects accidental checkpoint edits, not an
attacker who can rewrite both state and seal.
"""
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import json
import math
import operator
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError as exc:
    raise SystemExit("Missing dependency: jsonschema. Use an approved environment with requirements.txt installed; no automatic installation is performed.") from exc

ROOT = Path(__file__).resolve().parents[1]
MAX_JSON_BYTES = 16 * 1024 * 1024
VERSION = '1.0.0'


class SkillError(ValueError):
    """A actionable input, schema, integrity, or policy error."""


def _pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise SkillError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def _bad_constant(value: str) -> None:
    raise SkillError(f'Non-finite JSON number: {value}')


def _finite_float(value: str) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise SkillError('Non-finite JSON float')
    return number


def load_json(path: Path) -> Any:
    if path.stat().st_size > MAX_JSON_BYTES:
        raise SkillError(f'JSON exceeds {MAX_JSON_BYTES} bytes; partition the job without dropping material content.')
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=_pairs, parse_constant=_bad_constant, parse_float=_finite_float)


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def write_json(path: Path, value: Any) -> None:
    """Atomic replacement inside an explicitly chosen job directory."""
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    temp.replace(path)


CORE = load_json(ROOT / 'schemas/core.schema.json')
POLICY = load_json(ROOT / 'workflows/policy.json')
PIPELINE = load_json(ROOT / 'workflows/pipeline.json')
STAGES = {stage['id']: stage for stage in PIPELINE['stages']}


def schema_for(definition: str) -> dict[str, Any]:
    """Bundle only reachable definitions; no remote schema retrieval is used."""
    needed: set[str] = set()
    def collect(value: Any) -> None:
        if isinstance(value, dict):
            for key, child in value.items():
                if key == '$ref' and child.startswith('#/$defs/'):
                    name = child.split('/')[-1]
                    if name not in needed:
                        needed.add(name)
                        collect(CORE['$defs'][name])
                else:
                    collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)
    collect({'$ref': f'#/$defs/{definition}'})
    return {'$schema': CORE['$schema'], '$ref': f'#/$defs/{definition}', '$defs': {k: CORE['$defs'][k] for k in sorted(needed)}}


def validate_schema(definition: str, value: Any) -> None:
    validator = Draft202012Validator(schema_for(definition), format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(value), key=lambda e: str(list(e.absolute_path)))
    if errors:
        messages = [f"/{'/'.join(map(str, e.absolute_path))}: {e.message}" for e in errors[:12]]
        raise SkillError(f'{definition} schema validation failed:\n' + '\n'.join(messages))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SkillError(message)


def unique(items: list[dict[str, Any]], field: str = 'id', label: str = 'objects') -> None:
    values = [item[field] for item in items]
    require(len(values) == len(set(values)), f'Duplicate {field} in {label}')


def validate_input(data: dict[str, Any]) -> None:
    validate_schema('Input', data)
    unique(data['responses'] + data['context_sources'], label='sources')
    require(all(s['kind'] == 'response' for s in data['responses']), 'responses must have kind=response')
    require(all(s['kind'] == 'user_context' for s in data['context_sources']), 'context_sources must have kind=user_context')
    require('CANDIDATE' not in {s['id'] for s in data['responses']}, 'CANDIDATE is reserved for comparative evaluation')


def units_of(state: dict[str, Any]) -> list[dict[str, Any]]:
    units = [u for ex in state['extractions'] for u in ex['units']]
    units += [u for case in state['resolutions'] for u in case['new_units']]
    if state['discovery']:
        units += state['discovery']['new_units']
    return units


def evidence_of(state: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [e for case in state['resolutions'] for e in case['evidence']]
    if state['discovery']:
        rows += state['discovery']['evidence']
    return rows


def links_of(state: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [e for case in state['resolutions'] for e in case['evidence_links']]
    if state['discovery']:
        rows += state['discovery']['evidence_links']
    return rows


def all_dispositions(state: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [case['disposition'] for case in state['resolutions']]
    if state['discovery']:
        rows.append(state['discovery']['disposition'])
    return rows


def approved(state: dict[str, Any]) -> tuple[set[str], dict[str, dict[str, str]], set[str], set[str]]:
    accepted: set[str] = set()
    conditional: dict[str, dict[str, str]] = {}
    rejected: set[str] = set()
    unresolved: set[str] = set()
    for d in all_dispositions(state):
        accepted.update(d['accepted_ids'])
        conditional.update({row['unit_id']: row for row in d['conditional']})
        rejected.update(d['rejected_ids'])
        unresolved.update(d['unresolved_ids'])
    return accepted, conditional, rejected, unresolved


def ensure_refs(ids: list[str] | set[str], valid: set[str], label: str) -> None:
    missing = set(ids) - valid
    require(not missing, f'{label}: dangling references {sorted(missing)}')


def safe_calculate(expression: str) -> float:
    """Evaluate a bounded arithmetic AST, not Python code or function calls."""
    require(len(expression) <= 500, 'Calculation expression too long')
    tree = ast.parse(expression, mode='eval')
    require(len(list(ast.walk(tree))) <= 100, 'Calculation is too complex')
    binary = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}
    unary = {ast.UAdd: operator.pos, ast.USub: operator.neg}
    def visit(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            val = float(node.value)
        elif isinstance(node, ast.UnaryOp) and type(node.op) in unary:
            val = unary[type(node.op)](visit(node.operand))
        elif isinstance(node, ast.BinOp) and type(node.op) in binary:
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Pow):
                require(abs(right) <= 20 and not (left < 0 and not right.is_integer()), 'Exponent outside safe arithmetic limits')
            val = binary[type(node.op)](left, right)
        else:
            raise SkillError('Calculation contains a forbidden AST node; only literal arithmetic is accepted')
        require(isinstance(val, (float, int)) and math.isfinite(val) and abs(val) <= 1e50, 'Calculation result outside finite limits')
        return float(val)
    try:
        return visit(tree)
    except (ZeroDivisionError, OverflowError, SyntaxError) as exc:
        raise SkillError(f'Invalid calculation: {exc}') from exc


def validate_units(data: dict[str, Any], state: dict[str, Any], new: list[dict[str, Any]], source_id: str | None = None) -> None:
    old = units_of(state)
    unique(old + new, label='knowledge units')
    mapping = {u['id']: u for u in old + new}
    contract = state['contract']
    assert contract is not None
    reqs = {r['id'] for r in contract['requirements']}
    assumptions = {r['id'] for r in contract['assumptions']}
    objectives = {r['id'] for r in contract['objectives']}
    sources = {s['id']: s for s in data['responses'] + data['context_sources']}
    for u in new:
        ensure_refs(u['requirement_ids'], reqs, 'unit requirements')
        ensure_refs(u['assumption_ids'], assumptions, 'unit assumptions')
        ensure_refs(u['objective_ids'], objectives, 'unit objectives')
        ensure_refs(u['dependency_ids'], set(mapping), 'unit dependencies')
        if source_id:
            require(u['origin'] == 'response' and bool(u['provenance']), 'Extracted units require response origin and exact provenance')
            require(all(p['source_id'] == source_id for p in u['provenance']), 'An extraction may only quote its assigned response')
        else:
            require(u['origin'] == 'generated' and bool(u['derivation_summary']), 'New units require generated origin and a concise derivation summary')
        for span in u['provenance']:
            require(span['source_id'] in sources, 'Unknown provenance source')
            text = sources[span['source_id']]['text']
            require(0 <= span['start'] < span['end'] <= len(text), 'Invalid Unicode code-point span')
            require(text[span['start']:span['end']] == span['quote'], 'Provenance quote does not match the immutable source span')
    active: set[str] = set()
    seen: set[str] = set()
    def visit(uid: str) -> None:
        require(uid not in active, 'Knowledge dependency cycle detected')
        if uid in seen:
            return
        active.add(uid)
        for dep in mapping[uid]['dependency_ids']:
            visit(dep)
        active.remove(uid)
        seen.add(uid)
    for uid in mapping:
        visit(uid)


def validate_evidence(data: dict[str, Any], state: dict[str, Any], new_e: list[dict[str, Any]], new_l: list[dict[str, Any]], new_units: list[dict[str, Any]]) -> None:
    evidence = evidence_of(state) + new_e
    links = links_of(state) + new_l
    unique(evidence, label='evidence')
    unique(links, label='evidence links')
    require(len(evidence) <= data['policy']['max_evidence_items'], 'Evidence budget exceeded; report the limit rather than discarding evidence silently')
    contexts = {s['id']: s for s in data['context_sources']}
    for e in new_e:
        if e['uri']:
            require(e['uri'].startswith(('https://', 'http://')), 'Evidence URI must use http(s), not a local or executable scheme')
        if e['kind'] == 'user_context':
            require(e['source_id'] in contexts and e['access'] == 'provided', 'User-context evidence must refer to an actual supplied context source')
            require(e['excerpt'] in contexts[e['source_id']]['text'], 'User-context evidence excerpt is not present in its source')
        elif e['kind'] == 'calculation':
            require(e['calculation'] is not None, 'Calculation evidence requires an expression and result')
            expected = safe_calculate(e['calculation']['expression'])
            require(math.isclose(expected, e['calculation']['result'], rel_tol=1e-9, abs_tol=1e-12), 'Calculation evidence has the wrong result')
        elif e['kind'] == 'unavailable':
            require(e['access'] == 'not_accessed', 'Unavailable evidence cannot be marked retrieved')
        else:
            require(e['calculation'] is None, 'Only calculation evidence may contain a calculation')
            if e['access'] == 'retrieved':
                require(bool(e['uri']) and bool(e['retrieved_at']), 'Retrieved external evidence requires a URI and retrieval timestamp')
                require(data['policy']['research'] == 'allowed', 'provided_only jobs cannot claim external retrieval')
        if e['access'] == 'not_accessed':
            require(e['quality']['freshness'] != 'current_for_question', 'Unopened evidence cannot be certified current')
    ids = {e['id'] for e in evidence}
    unit_ids = {u['id'] for u in units_of(state) + new_units}
    for link in new_l:
        ensure_refs([link['evidence_id']], ids, 'evidence link')
        ensure_refs([link['unit_id']], unit_ids, 'evidence link target')


def usable_evidence(e: dict[str, Any], link: dict[str, Any]) -> bool:
    return (e['access'] in ('retrieved', 'provided') and e['kind'] != 'unavailable'
            and e['quality']['freshness'] in ('current_for_question', 'not_time_sensitive')
            and e['quality']['directness'] == 'direct' and e['quality']['authority'] == 'appropriate'
            and link['applicability'] == 'direct')


def fact_gate(unit: dict[str, Any], evidence: list[dict[str, Any]], links: list[dict[str, Any]]) -> tuple[bool, str]:
    if unit['epistemic_type'] not in ('external_fact', 'supplied_fact'):
        return True, 'Not an empirical fact gate; deductions and judgments still need semantic review.'
    mapping = {e['id']: e for e in evidence}
    relevant = [l for l in links if l['unit_id'] == unit['id'] and usable_evidence(mapping[l['evidence_id']], l)]
    if any(l['stance'] == 'refutes' for l in relevant):
        return False, 'Direct applicable refuting evidence remains; narrow scope or preserve the dispute.'
    support = [mapping[l['evidence_id']] for l in relevant if l['stance'] == 'supports']
    if unit['epistemic_type'] == 'supplied_fact':
        support = [e for e in support if e['kind'] == 'user_context']
    else:
        support = [e for e in support if e['kind'] in ('primary', 'official_documentation', 'empirical', 'secondary') and e['access'] == 'retrieved']
    return bool(support), 'A direct, applicable, accessed supporting source is required; model agreement is not evidence.'


def validate_disposition(d: dict[str, Any], domain: set[str]) -> None:
    conditional_ids = [r['unit_id'] for r in d['conditional']]
    require(len(conditional_ids) == len(set(conditional_ids)), 'Duplicate conditional disposition')
    combined = d['accepted_ids'] + d['rejected_ids'] + conditional_ids + d['unresolved_ids']
    require(len(combined) == len(set(combined)), 'Overlapping dispositions')
    require(set(combined) == domain, f'Dispositions must partition their domain exactly; missing={sorted(domain-set(combined))}, extra={sorted(set(combined)-domain)}')


def readiness(assessment: dict[str, Any]) -> float:
    # Deliberately NOT a probability or evidence gate.
    return round(sum(POLICY['readiness_weights'][key] * POLICY['readiness_components'][key][assessment[key]] for key in POLICY['readiness_weights']), 4)


def route_cluster(data: dict[str, Any], state: dict[str, Any], cluster: dict[str, Any]) -> dict[str, Any]:
    mapping = {u['id']: u for u in units_of(state)}
    units = [mapping[i] for i in cluster['unit_ids']]
    rels = [r for r in state['alignment']['relations'] if r['cluster_id'] == cluster['id']]
    conflicts = [r for r in rels if r['kind'] == 'contradicts']
    routes: list[str] = []
    if any(r['certainty'] != 'clear' for r in rels):
        routes.append('normalize')
    for r in conflicts:
        routes.append(POLICY['conflict_routes'][r['conflict_type']])
    if any(r['kind'] in ('different_scope', 'different_time', 'different_abstraction') for r in rels):
        routes.append('normalize')
    if any(r['kind'] == 'tradeoff' for r in rels):
        routes.append('tradeoff')
    # Agreement and uniqueness still require evidence for empirical assertions.
    if any(u['epistemic_type'] in ('external_fact', 'supplied_fact') for u in units):
        routes.append('evidence')
    if any(u['kind'] == 'metric' and u['epistemic_type'] == 'deduction' for u in units):
        routes.append('quantitative')
    if not routes:
        if len(units) == 1:
            routes.append('unique')
        elif any(r['kind'] == 'refines' for r in rels):
            routes.append('refinement')
        else:
            routes.append('fusion')
    routes = list(dict.fromkeys(routes))
    importance = max(POLICY['priority'][u['importance']] for u in units)
    certainty_penalty = 0.25 if any(r['certainty'] != 'clear' for r in rels) else 0.0
    priority = min(1.0, importance * (1.0 - min(readiness(u['assessment']) for u in units)) + certainty_penalty)
    return {'cluster_id': cluster['id'], 'routes': routes, 'priority_heuristic': round(priority, 4), 'not_a_probability': True}


def validate_output(data: dict[str, Any], state: dict[str, Any], output: dict[str, Any]) -> None:
    stage = state['stage']
    validate_schema(STAGES[stage]['output_definition'], output)
    contract = state['contract']
    reqs = {r['id'] for r in contract['requirements']} if contract else set()
    existing = {u['id']: u for u in units_of(state)}
    if stage == 'specify':
        for key in ('requirements', 'criteria', 'assumptions', 'objectives'):
            unique(output[key], label=key)
        require(math.isclose(sum(c['weight'] for c in output['criteria']), 1.0, abs_tol=1e-9), 'Criterion weights must sum to 1')
        return
    if stage == 'extract':
        sid = data['responses'][state['source_index']]['id']
        require(output['source_id'] == sid, 'Extraction source_id does not match the current task')
        require(len(output['units']) <= data['policy']['max_units_per_source'], 'Unit budget exceeded; partition the input explicitly')
        validate_units(data, state, output['units'], source_id=sid)
        return
    if stage == 'align':
        unique(output['clusters'], label='clusters')
        unique(output['relations'], label='relations')
        require(len(output['clusters']) <= data['policy']['max_clusters'], 'Cluster budget exceeded')
        members = [uid for c in output['clusters'] for uid in c['unit_ids']]
        require(len(members) == len(set(members)) and set(members) == set(existing), 'Clusters must partition every extracted unit exactly once')
        clusters = {c['id']: c for c in output['clusters']}
        pairs: set[tuple[str, str, str]] = set()
        for c in output['clusters']:
            ensure_refs(c['requirement_ids'], reqs, 'cluster requirements')
        for r in output['relations']:
            require(r['cluster_id'] in clusters, 'Unknown relationship cluster')
            require(r['left_id'] != r['right_id'], 'Self-relations are forbidden')
            ensure_refs([r['left_id'], r['right_id']], set(clusters[r['cluster_id']]['unit_ids']), 'relationship endpoints')
            pair = (r['cluster_id'], r['left_id'], r['right_id'])
            require(pair not in pairs, 'Duplicate directed relationship')
            pairs.add(pair)
            if r['kind'] == 'contradicts':
                require(r['conflict_type'] != 'none', 'Contradiction requires a conflict_type')
            else:
                require(r['conflict_type'] == 'none', 'Only contradicts relations carry conflict_type')
        # An N-way cluster may use a connected comparison graph; all-pairs work is not required.
        for c in output['clusters']:
            reached = {c['unit_ids'][0]}
            edges = [r for r in output['relations'] if r['cluster_id'] == c['id']]
            while True:
                more = set(reached)
                for r in edges:
                    if r['left_id'] in reached or r['right_id'] in reached:
                        more.update((r['left_id'], r['right_id']))
                if more == reached:
                    break
                reached = more
            require(reached == set(c['unit_ids']), 'Every multi-unit cluster requires a connected comparison graph')
        return
    if stage in ('resolve', 'discover'):
        new = output['new_units']
        validate_units(data, state, new)
        validate_evidence(data, state, output['evidence'], output['evidence_links'], new)
        mapping = {**existing, **{u['id']: u for u in new}}
        if stage == 'resolve':
            cluster = state['alignment']['clusters'][state['cluster_index']]
            require(output['cluster_id'] == cluster['id'], 'Resolution targets the wrong cluster')
            domain = set(cluster['unit_ids']) | {u['id'] for u in new}
        else:
            domain = {u['id'] for u in new}
        validate_disposition(output['disposition'], domain)
        ev = evidence_of(state) + output['evidence']
        links = links_of(state) + output['evidence_links']
        for uid in output['disposition']['accepted_ids']:
            ok, why = fact_gate(mapping[uid], ev, links)
            require(ok, f'Cannot accept {uid}: {why}')
            require(mapping[uid]['assessment']['assumption_status'] != 'contradicted', f'{uid} relies on a contradicted assumption')
        if stage == 'resolve':
            accepted_here=set(output['disposition']['accepted_ids'])
            for relation in state['alignment']['relations']:
                if relation['cluster_id']==output['cluster_id'] and relation['kind']=='contradicts':
                    require(not {relation['left_id'],relation['right_id']} <= accepted_here, 'Contradictory units cannot both be accepted unconditionally; normalize into new units or conditionalize explicitly')
            if output['disposition']['unresolved_ids']:
                require(bool(output['residual_uncertainties']), 'Unresolved cases need explicit residual uncertainty')
            if output['action'] == 'drop':
                require(set(output['disposition']['rejected_ids']) == domain, 'drop must reject every unit in the case')
            if output['action'] == 'unresolved':
                require(bool(output['disposition']['unresolved_ids']), 'unresolved action requires unresolved units')
        else:
            unique(output['gaps'], label='gaps')
            unique(output['insights'], label='insights')
            for gap in output['gaps']:
                ensure_refs(gap['requirement_ids'], reqs, 'gap requirements')
                ensure_refs(gap['resolution_unit_ids'], set(mapping), 'gap resolution')
                if gap['status'] == 'resolved':
                    require(bool(gap['resolution_unit_ids']), 'Resolved gap requires a unit')
                    prior_accepted,prior_conditional,_,_=approved(state)
                    now_approved=prior_accepted|set(prior_conditional)|set(output['disposition']['accepted_ids'])|{row['unit_id'] for row in output['disposition']['conditional']}
                    require(set(gap['resolution_unit_ids']) <= now_approved, 'A gap cannot be resolved by rejected or unresolved units')
            for insight in output['insights']:
                ensure_refs(insight['derived_from_unit_ids'], set(mapping), 'insight premises')
                require(insight['generated_unit_id'] in domain, 'Insight must point to a newly generated unit')
                require(mapping[insight['generated_unit_id']]['epistemic_type'] in ('deduction', 'judgment', 'hypothesis'), 'Emergent insights cannot manufacture empirical facts')
        return
    accepted, conditional, rejected, unresolved = approved(state)
    allowed = accepted | set(conditional)
    if stage == 'plan':
        unique(output['sections'], label='plan sections')
        unique(output['excluded_units'], field='unit_id', label='plan exclusions')
        included = set(output['included_unit_ids'])
        excluded = {r['unit_id'] for r in output['excluded_units']}
        require(not included & excluded and included | excluded == allowed, 'Plan must account for every approved unit exactly once, as included or deliberately excluded')
        sections = set()
        for sec in output['sections']:
            ensure_refs(sec['unit_ids'], included, 'section units')
            ensure_refs(sec['requirement_ids'], reqs, 'section requirements')
            sections.update(sec['unit_ids'])
        require(sections == included, 'Section plan must cover every included unit')
        for uid in sorted(included):
            ensure_refs(existing[uid]['dependency_ids'], included, f'dependencies of included unit {uid}')
            if set(existing[uid]['dependency_ids']) & set(conditional):
                require(uid in conditional, 'Conditional premises cannot silently support an unconditional conclusion')
        required_disclosures = [conditional[uid]['residual_uncertainty'] for uid in sorted(included & set(conditional))]
        required_disclosures += [text for case in state['resolutions'] for text in case['residual_uncertainties']]
        required_disclosures += [g['description'] for g in state['discovery']['gaps'] if g['status'] == 'open']
        require(set(required_disclosures) <= set(output['uncertainties_to_disclose']), 'Plan dropped an explicit uncertainty; carry required disclosure strings verbatim')
        return
    if stage == 'compose':
        unique(output['sections'], label='candidate sections')
        expected_sections = state['plan']['sections']
        require([s['id'] for s in output['sections']] == [s['id'] for s in expected_sections], 'Candidate section IDs and order must match the plan')
        ev = {e['id']: e for e in evidence_of(state)}
        linked_units = {(l['evidence_id'], l['unit_id']) for l in links_of(state) if l['stance'] == 'supports'}
        covered: set[str] = set()
        assertions = [a for sec in output['sections'] for a in sec['assertions']]
        unique(assertions, label='candidate assertions')
        for section, sec_plan in zip(output['sections'], expected_sections):
            for assertion in section['assertions']:
                require(assertion['text'] in section['text'], 'Assertion text must occur exactly in its section for traceability')
                ensure_refs(assertion['unit_ids'], set(sec_plan['unit_ids']), 'assertion units')
                ensure_refs(assertion['evidence_ids'], set(ev), 'assertion evidence')
                covered.update(assertion['unit_ids'])
                for eid in assertion['evidence_ids']:
                    require(any((eid, uid) in linked_units for uid in assertion['unit_ids']), 'Citation does not support any unit in the assertion')
                    require(ev[eid]['access'] != 'not_accessed', 'Unopened evidence cannot be cited as verified')
                if set(assertion['unit_ids']) & set(conditional):
                    require(assertion['conditional'], 'A conditional unit lost its qualification in the candidate')
                if assertion['kind'] == 'fact':
                    for uid in assertion['unit_ids']:
                        require(existing[uid]['epistemic_type'] in ('external_fact', 'supplied_fact', 'deduction'), 'Judgment or hypothesis cannot be rendered as fact')
                        if existing[uid]['epistemic_type'] in ('external_fact', 'supplied_fact') and uid not in conditional:
                            ok, why = fact_gate(existing[uid], list(ev.values()), links_of(state))
                            require(ok, f'Candidate factual assertion fails evidence gate: {why}')
                            supporting = {l['evidence_id'] for l in links_of(state) if l['unit_id'] == uid and l['stance'] == 'supports'}
                            require(bool(set(assertion['evidence_ids']) & supporting), 'Factual assertion is missing a supporting citation')
            cited = re.findall(r'\[(E[A-Za-z0-9._-]+)\]', section['text'])
            ensure_refs(cited, set(ev), 'inline citation')
        required_units = {uid for uid in state['plan']['included_unit_ids'] if existing[uid]['importance'] in ('critical','high')}
        require(required_units <= covered, 'Candidate lost a high/critical planned knowledge unit')
        require(set(state['plan']['uncertainties_to_disclose']) <= set(output['limitations']), 'Candidate removed an uncertainty disclosure')
        return
    if stage == 'critique':
        require(output['reviewer_context'] == data['policy']['critic_context'], 'Critic context cannot claim stronger independence than declared in the immutable job policy')
        unique(output['coverage'], field='requirement_id', label='coverage results')
        require({r['requirement_id'] for r in output['coverage']} == reqs, 'Review must assess every requirement exactly once')
        sec_ids = {s['id'] for s in state['candidate']['sections']}
        for row in output['coverage']:
            ensure_refs(row['section_ids'], sec_ids, 'review coverage sections')
        require(len(output['checks']) == len(POLICY['checks']) and {c['name'] for c in output['checks']} == set(POLICY['checks']), 'Review must report every mandatory semantic check exactly once')
        for row in output['checks']:
            ensure_refs(row['unit_ids'], set(existing), 'review check units')
        expected = {(s['id'], c['id']) for s in data['responses'] + [{'id':'CANDIDATE'}] for c in contract['criteria']}
        actual = [(r['candidate_id'],r['criterion_id']) for r in output['scores']]
        require(len(actual) == len(set(actual)) and set(actual) == expected, 'Review must score every response and CANDIDATE against every criterion, exactly once')


def release_report(data: dict[str, Any], state: dict[str, Any]) -> dict[str, Any]:
    review = state['review']
    require(review is not None, 'A completed critique is required')
    contract = state['contract']
    blocking: list[str] = []
    qualifications: list[str] = []
    findings = {r['requirement_id']: r for r in review['coverage']}
    for req in contract['requirements']:
        row = findings[req['id']]
        if req['necessity'] == 'must' and row['status'] != 'pass':
            blocking.append(f"Requirement {req['id']} did not pass: {row['rationale']}")
        elif row['status'] in ('fail','partial'):
            qualifications.append(f"Requirement {req['id']}: {row['status']}")
    for check in review['checks']:
        if check['status'] != 'pass':
            blocking.append(f"{check['name']}: {check['status']} — {check['detail']}")
    mapping = {u['id']: u for u in units_of(state)}
    accepted, conditional, rejected, unresolved = approved(state)
    for uid in sorted(unresolved):
        if mapping[uid]['importance'] in ('critical','high'):
            blocking.append(f'Material unresolved unit: {uid}')
        else:
            qualifications.append(f'Unresolved lower-impact unit: {uid}')
    assumptions={a['id']:a for a in contract['assumptions']}
    for uid in state['plan']['included_unit_ids']:
        for aid in mapping[uid]['assumption_ids']:
            assumption=assumptions[aid]
            if assumption['status']=='contradicted':
                blocking.append(f'Included unit {uid} relies on contradicted assumption {aid}')
            elif assumption['status']=='unverified':
                qualifications.append(f'Unverified assumption {aid}: {assumption["statement"]}')
                if data['policy']['stakes']=='high' and assumption['importance']=='critical':
                    blocking.append(f'High-stakes critical assumption requires review: {aid}')
        if uid in conditional:
            qualifications.append(f'Conditional unit {uid}: {conditional[uid]["condition"]}')
            if data['policy']['stakes'] == 'high' and mapping[uid]['importance'] == 'critical':
                blocking.append(f'High-stakes critical condition requires human review: {uid}')
    for gap in state['discovery']['gaps']:
        if gap['status'] == 'open':
            (blocking if gap['importance'] in ('critical','high') else qualifications).append(f"Open gap {gap['id']}: {gap['description']}")
    score_map = {(r['candidate_id'],r['criterion_id']):r['score'] for r in review['scores']}
    totals = {sid: round(sum(c['weight'] * score_map[(sid,c['id'])]/4 for c in contract['criteria']),6) for sid in [s['id'] for s in data['responses']] + ['CANDIDATE']}
    critical_regressions = []
    for criterion in contract['criteria']:
        if criterion['critical']:
            best = max(score_map[(r['id'],criterion['id'])] for r in data['responses'])
            if score_map[('CANDIDATE',criterion['id'])] < best - POLICY['critical_score_regression_tolerance']:
                critical_regressions.append(criterion['id'])
    if critical_regressions:
        blocking.append('Critical rubric regression: ' + ', '.join(critical_regressions))
    best_total = max(v for k,v in totals.items() if k != 'CANDIDATE')
    stronger = totals['CANDIDATE'] > best_total and bool(review['material_improvements']) and review['comparison'] == 'improved' and not critical_regressions and not review['regressions']
    if review['comparison'] == 'worse' or totals['CANDIDATE'] < best_total:
        blocking.append('Candidate has not met the no-regression quality gate')
    improvement = 'supported_by_rubric' if stronger else ('tradeoff' if review['comparison']=='tradeoff' else ('no_material_gain' if review['comparison']=='no_material_gain' else 'not_established'))
    if not stronger:
        qualifications.append('Strict improvement over the best input has not been established; do not label the result optimal.')
    if review['reviewer_context'] == 'same_context':
        qualifications.append('Critique used the same conversation context; it was not an independent evaluation.')
    if not review['identity_blinded'] or not review['order_swapped']:
        qualifications.append('Source blinding or order-swap bias control was not fully performed.')
    if data['policy']['mode']=='rigorous' and review['reviewer_context']=='same_context':
        blocking.append('Rigorous mode requires an actually isolated or external critic for release')
    qualifications.extend(review['limitations'])
    status = 'needs_review' if blocking else ('completed_qualified' if qualifications else 'completed')
    report = {'schema_valid':True,'semantic_checks_are_model_judgments':True,'release_status':status,'improvement':improvement,'blocking_issues':list(dict.fromkeys(blocking)),'qualifications':list(dict.fromkeys(qualifications)),'scores':totals,'critical_regressions':critical_regressions,'revision_round':state['revision_round'],'checks':review['checks']}
    validate_schema('ValidationResult', report)
    return report


def task_id(state: dict[str, Any]) -> str:
    return f"{state['stage']}-{state['source_index']}-{state['cluster_index']}-r{state['revision_round']}"


def initial_state(data: dict[str, Any]) -> dict[str, Any]:
    return {'schema_version':VERSION,'job_id':data['job_id'],'input_sha256':digest(data),'stage':'specify','source_index':0,'cluster_index':0,'revision_round':0,'contract':None,'extractions':[],'alignment':None,'resolutions':[],'discovery':None,'plan':None,'candidate':None,'review':None,'history':[],'status':'running','failure_attempts':{},'events':[]}


def save_state(workdir: Path, state: dict[str, Any]) -> None:
    validate_schema('State', state)
    write_json(workdir/'state.json',state)
    write_json(workdir/'state-seal.json',{'sha256':digest(state),'purpose':'Accidental-change detection, not tamper-proof authentication'})


def init_job(input_path: Path, workdir: Path) -> dict[str, Any]:
    data = load_json(input_path)
    validate_input(data)
    require(not workdir.exists(), 'Job directory already exists; use a new empty path. Existing user files will not be overwritten.')
    workdir.mkdir(parents=True)
    write_json(workdir/'input.json',data)
    (workdir/'submissions').mkdir()
    state = initial_state(data)
    save_state(workdir,state)
    return {'job_id':data['job_id'],'stage':'specify','workdir':str(workdir.resolve())}


def load_job(workdir: Path) -> tuple[dict[str, Any],dict[str, Any]]:
    data = load_json(workdir/'input.json')
    state = load_json(workdir/'state.json')
    seal = load_json(workdir/'state-seal.json')
    validate_input(data)
    validate_schema('State',state)
    require(state['input_sha256']==digest(data),'Immutable input has changed; start a new job and retain the old audit record')
    require(seal['sha256']==digest(state),'Checkpoint changed outside the controller; recover from the audit submissions rather than bypassing the seal')
    return data,state


def next_task(data: dict[str, Any],state: dict[str, Any]) -> dict[str, Any]:
    require(state['stage']!='done','The job is finished; export the result instead')
    stage=state['stage']
    inputs: dict[str,Any]={'request':data['request'],'policy':data['policy']}
    if stage!='specify':
        inputs['contract']=state['contract']
    if stage=='specify':
        inputs['context_sources']=data['context_sources']
    elif stage=='extract':
        source=data['responses'][state['source_index']]
        inputs['source']={k:v for k,v in source.items() if k!='label'}
        inputs['recommended_unit_id_prefix']=source['id']+'.'
    elif stage=='align':
        inputs['units']=units_of(state)
    elif stage=='resolve':
        cluster=state['alignment']['clusters'][state['cluster_index']]
        inputs['cluster']=cluster
        inputs['units']=[u for u in units_of(state) if u['id'] in cluster['unit_ids']]
        inputs['relations']=[r for r in state['alignment']['relations'] if r['cluster_id']==cluster['id']]
        inputs['route']=route_cluster(data,state,cluster)
        inputs['context_sources']=data['context_sources']
        inputs['existing_evidence']=evidence_of(state)
        inputs['existing_evidence_links']=links_of(state)
        inputs['existing_unit_ids']=[u['id'] for u in units_of(state)]
    elif stage=='discover':
        inputs['units']=units_of(state)
        inputs['resolutions']=state['resolutions']
        inputs['context_sources']=data['context_sources']
    elif stage=='plan':
        inputs['units']=units_of(state)
        inputs['resolutions']=state['resolutions']
        inputs['discovery']=state['discovery']
        if state['review']:
            inputs['revision_instructions']=state['review']['revision_instructions']
            inputs['previous_candidate']=state['candidate']
    elif stage=='compose':
        included=set(state['plan']['included_unit_ids'])
        inputs['plan']=state['plan']
        inputs['units']=[u for u in units_of(state) if u['id'] in included]
        inputs['evidence']=evidence_of(state)
        inputs['evidence_links']=links_of(state)
        inputs['conditional_units']=list(approved(state)[1].values())
    elif stage=='critique':
        inputs['candidate']=state['candidate']
        inputs['responses']=[{'id':s['id'],'text':s['text']} for s in reversed(data['responses'])]
        inputs['units']=units_of(state)
        inputs['evidence']=evidence_of(state)
        inputs['evidence_links']=links_of(state)
        inputs['plan']=state['plan']
    definition=STAGES[stage]['output_definition']
    local=schema_for(definition)
    schema={'$schema':CORE['$schema'],'type':'object','required':['task_id','output'],'additionalProperties':False,'properties':{'task_id':{'const':task_id(state)},'output':{'$ref':local['$ref']}},'$defs':local['$defs']}
    common=(ROOT/'prompts/00-common.md').read_text(encoding='utf-8')
    specific=(ROOT/STAGES[stage]['prompt']).read_text(encoding='utf-8')
    if stage=='resolve':
        specific+='\n\n'+'\n\n'.join((ROOT/f'prompts/route-{route}.md').read_text(encoding='utf-8') for route in inputs['route']['routes'])
    return {'task_id':task_id(state),'stage':stage,'instructions':common+'\n\n'+specific,'inputs':inputs,'output_schema':schema,'submission':'Return one JSON object with task_id and output; no prose or fences. Do not write or edit state.json.'}


def advance(data: dict[str,Any],state: dict[str,Any],envelope: dict[str,Any]) -> dict[str,Any]:
    require(state['stage']!='done','Cannot submit to a completed job')
    require(set(envelope)=={'task_id','output'},'Submission requires exactly task_id and output')
    require(envelope['task_id']==task_id(state),'Stale or mismatched task_id')
    output=envelope['output']
    validate_output(data,state,output)
    new=copy.deepcopy(state)
    stage=state['stage']
    if stage=='specify':
        new['contract']=output; new['stage']='extract'
    elif stage=='extract':
        new['extractions'].append(output); new['source_index']+=1
        if new['source_index']==len(data['responses']):new['stage']='align'
    elif stage=='align':
        new['alignment']=output; new['stage']='resolve'
    elif stage=='resolve':
        new['resolutions'].append(output); new['cluster_index']+=1
        if new['cluster_index']==len(new['alignment']['clusters']):new['stage']='discover'
    elif stage=='discover':
        new['discovery']=output; new['stage']='plan'
    elif stage=='plan':
        new['plan']=output; new['stage']='compose'
    elif stage=='compose':
        new['candidate']=output; new['stage']='critique'
    elif stage=='critique':
        new['review']=output
        report=release_report(data,new)
        if report['blocking_issues'] and new['revision_round']<data['policy']['max_revisions'] and output['revision_instructions']:
            new['history'].append({'revision_round':new['revision_round'],'plan':new['plan'],'candidate':new['candidate'],'review':new['review']})
            new['revision_round']+=1; new['stage']='plan'
        else:
            new['stage']='done'; new['status']=report['release_status']
    event={'seq':len(state['events'])+1,'at':datetime.now(timezone.utc).isoformat(),'task_id':task_id(state),'stage':stage,'result_sha256':digest(envelope),'state_sha256':digest(state)}
    new['events'].append(event)
    validate_schema('State',new)
    return new


def submit(workdir: Path,result_path: Path) -> dict[str,Any]:
    data,state=load_job(workdir)
    key=task_id(state)
    require(state['failure_attempts'].get(key,0)<=data['policy']['max_schema_retries'],'Schema retry budget exhausted; inspect the validation errors and start a corrected job explicitly')
    try:
        envelope=load_json(result_path)
        new=advance(data,state,envelope)
    except (SkillError, json.JSONDecodeError) as exc:
        state['failure_attempts'][key]=state['failure_attempts'].get(key,0)+1
        save_state(workdir,state)
        raise SkillError(str(exc)) from exc
    archive=workdir/'submissions'/f"{len(new['events']):04d}-{key}.json"
    require(not archive.exists(),'Submission archive collision')
    write_json(archive,envelope)
    save_state(workdir,new)
    return {'accepted':True,'next_stage':new['stage'],'status':new['status'],'revision_round':new['revision_round']}


def export_job(workdir: Path,outdir: Path) -> dict[str,Any]:
    data,state=load_job(workdir)
    require(state['stage']=='done','Export requires a completed critique, even for a qualified/partial result')
    require(not outdir.exists(),'Export directory exists; use a new path to preserve existing outputs')
    report=release_report(data,state)
    candidate=state['candidate']
    outdir.mkdir(parents=True)
    banner=''
    if report['release_status']=='needs_review':
        banner='> **Provisional — not cleared for action.** Material issues remain; see validation-report.json.\n\n'
    elif report['release_status']=='completed_qualified':
        banner='> **Qualified synthesis.** Review limitations and comparison status are recorded in validation-report.json.\n\n'
    text=f"# {candidate['title']}\n\n"+banner
    for sec in candidate['sections']:
        text+=f"## {sec['heading']}\n\n{sec['text']}\n\n"
    limitations=list(dict.fromkeys(candidate['limitations']+report['qualifications']+report['blocking_issues']))
    if limitations:text+='## Limitations\n\n'+'\n'.join('- '+x for x in limitations)+'\n\n'
    used={eid for sec in candidate['sections'] for a in sec['assertions'] for eid in a['evidence_ids']}
    if used:
        text+='## Evidence\n\n'
        for e in evidence_of(state):
            if e['id'] in used:
                text+=f"[{e['id']}] {e['title']}. {e['locator']}. Access: {e['access']}."
                if e['uri']:text+=f" Source: {e['uri']}"
                text+='\n\n'
    (outdir/'synthesis.md').write_text(text,encoding='utf-8')
    knowledge={'schema_version':VERSION,'job_id':data['job_id'],'original_request':data['request'],'sources':data['responses']+data['context_sources'],'policy':data['policy'],'contract':state['contract'],'units':units_of(state),'alignment':state['alignment'],'resolutions':state['resolutions'],'discovery':state['discovery'],'evidence':evidence_of(state),'evidence_links':links_of(state),'plan':state['plan']}
    validate_schema('ResolvedKnowledge',knowledge)
    write_json(outdir/'resolved-knowledge.json',knowledge)
    write_json(outdir/'validation-report.json',report)
    write_json(outdir/'run-state.json',state)
    write_json(outdir/'candidate.json',candidate)
    ledger='# Decision ledger\n\n'
    for case in state['resolutions']:
        ledger+=f"## {case['cluster_id']}: {case['action']}\n\n{case['rationale']}\n\n"
        for field in ('accepted_ids','rejected_ids','unresolved_ids'):
            ledger+=f"{field}: {', '.join(case['disposition'][field]) or 'none'}\n\n"
        for condition in case['disposition']['conditional']:
            ledger+=f"Conditional {condition['unit_id']}: {condition['condition']} — {condition['residual_uncertainty']}\n\n"
    (outdir/'decision-ledger.md').write_text(ledger,encoding='utf-8')
    uncertainty='# Uncertainties and release constraints\n\n'+ ('\n'.join('- '+x for x in limitations) if limitations else 'No material uncertainty was recorded. This is not proof that none exists.')+'\n'
    (outdir/'uncertainties.md').write_text(uncertainty,encoding='utf-8')
    return {'outdir':str(outdir.resolve()),'release_status':report['release_status'],'improvement':report['improvement'],'files':sorted(p.name for p in outdir.iterdir())}


def run_demo(fixture_name: str,workdir: Path) -> dict[str,Any]:
    require(re.fullmatch(r'[a-z0-9_-]+',fixture_name) is not None,'Invalid fixture name')
    fixture=ROOT/'fixtures'/fixture_name
    init_job(fixture/'input.json',workdir)
    replay=load_json(fixture/'replay.json')
    for step in replay:
        data,state=load_job(workdir)
        # Fixtures contain authored stage outputs, not model-generated outputs.
        packet=next_task(data,state)
        require(packet['stage']==step['stage'],'Fixture stage does not match controller state')
        path=workdir/'fixture-submission.json'
        write_json(path,{'task_id':packet['task_id'],'output':step['output']})
        submit(workdir,path)
    data,state=load_job(workdir)
    require(state['stage']=='done','Fixture replay did not finish')
    result=export_job(workdir,workdir/'output')
    result['execution']='deterministic fixture replay; no LLM was called'
    return result


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('init');p.add_argument('--input',type=Path,required=True);p.add_argument('--workdir',type=Path,required=True)
    p=sub.add_parser('next');p.add_argument('--workdir',type=Path,required=True)
    p=sub.add_parser('submit');p.add_argument('--workdir',type=Path,required=True);p.add_argument('--result',type=Path,required=True)
    p=sub.add_parser('status');p.add_argument('--workdir',type=Path,required=True)
    p=sub.add_parser('export');p.add_argument('--workdir',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p=sub.add_parser('validate');p.add_argument('--kind',choices=sorted(CORE['$defs']),required=True);p.add_argument('file',type=Path)
    p=sub.add_parser('demo');p.add_argument('--fixture',default='complementary');p.add_argument('--workdir',type=Path,required=True)
    args=parser.parse_args()
    try:
        if args.command=='init':result=init_job(args.input,args.workdir)
        elif args.command=='next':
            data,state=load_job(args.workdir); result=next_task(data,state)
            write_json(args.workdir/'task.json',result)
            (args.workdir/'task-prompt.md').write_text(result['instructions'],encoding='utf-8')
        elif args.command=='submit':result=submit(args.workdir,args.result)
        elif args.command=='status':
            data,state=load_job(args.workdir); result={'job_id':state['job_id'],'stage':state['stage'],'status':state['status'],'revision_round':state['revision_round'],'events':len(state['events'])}
            if state['stage']=='done':result['validation']=release_report(data,state)
        elif args.command=='export':result=export_job(args.workdir,args.out)
        elif args.command=='validate':
            value=load_json(args.file); validate_schema(args.kind,value)
            if args.kind=='Input':validate_input(value)
            result={'valid':True,'definition':args.kind,'note':'Schema-only validation except Input; job submission also checks referential and policy invariants.'}
        else:result=run_demo(args.fixture,args.workdir)
        print(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False));return 0
    except (SkillError,OSError,json.JSONDecodeError,SyntaxError,RecursionError) as exc:
        print(json.dumps({'error':str(exc),'action':'Correct the reported issue; do not bypass the validator or fabricate evidence.'},ensure_ascii=False),file=sys.stderr);return 2


if __name__=='__main__':
    raise SystemExit(main())
