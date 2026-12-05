"""Deterministic contract/policy tests. These do not call or evaluate a live LLM."""
from __future__ import annotations
import ast
import copy
import importlib.util
import json
import math
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import egcrs as e


def fixture(name='complementary'):
    return e.load_json(ROOT/'fixtures'/name/'input.json'),e.load_json(ROOT/'fixtures'/name/'replay.json')


def before(name,stage,occurrence=0):
    data,steps=fixture(name)
    state=e.initial_state(data)
    seen=0
    for step in steps:
        if step['stage']==stage:
            if seen==occurrence:return data,state,copy.deepcopy(step['output'])
            seen+=1
        state=e.advance(data,state,{'task_id':e.task_id(state),'output':step['output']})
    raise AssertionError('Stage not found')


def finished(name):
    data,steps=fixture(name)
    state=e.initial_state(data)
    for step in steps:
        state=e.advance(data,state,{'task_id':e.task_id(state),'output':step['output']})
    return data,state


class PackagingTests(unittest.TestCase):
    def test_all_schema_documents_are_valid_draft_2020_12(self):
        for file in (ROOT/'schemas').glob('*.schema.json'):
            with self.subTest(file=file.name):e.Draft202012Validator.check_schema(e.load_json(file))
        for name in e.CORE['$defs']:
            with self.subTest(definition=name):e.Draft202012Validator.check_schema(e.schema_for(name))

    def test_wrapper_refs_resolve_offline(self):
        from referencing import Registry, Resource
        registry=Registry().with_resource('urn:egcrs:1.0.0:core',Resource.from_contents(e.CORE))
        schema=e.load_json(ROOT/'schemas/input.schema.json')
        data,_=fixture()
        e.Draft202012Validator(schema,registry=registry).validate(data)

    def test_json_yaml_mirrors(self):
        try:import yaml
        except ImportError:self.skipTest('PyYAML unavailable: YAML mirror check not performed')
        for stem in ['schemas/core.schema','workflows/pipeline','workflows/policy']:
            with self.subTest(file=stem):
                self.assertEqual(e.load_json(ROOT/f'{stem}.json'),yaml.safe_load((ROOT/f'{stem}.yaml').read_text()))

    def test_skill_frontmatter_and_size(self):
        text=(ROOT/'SKILL.md').read_text()
        self.assertTrue(text.startswith('---\n'))
        head=text.split('---',2)[1]
        self.assertIn('name: compare-and-improve',head)
        desc=re.search(r'^description: (.+)$',head,re.M).group(1)
        self.assertLessEqual(len(desc),200)
        self.assertLess(len(text.splitlines()),500)

    def test_all_document_relative_links_exist(self):
        for file in list((ROOT/'references').glob('*.md'))+[ROOT/'SKILL.md',ROOT/'README.md']:
            for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',file.read_text()):
                if '://' not in target and not target.startswith('#'):
                    with self.subTest(file=file.name,target=target):self.assertTrue((file.parent/target.split('#')[0]).exists())

    def test_workflow_prompts_and_routes_exist(self):
        for stage in e.STAGES.values():
            self.assertTrue((ROOT/stage['prompt']).exists())
            self.assertIn(stage['output_definition'],e.CORE['$defs'])
        for route in set(e.POLICY['conflict_routes'].values())|{'unique','refinement','fusion'}:
            self.assertTrue((ROOT/f'prompts/route-{route}.md').exists())

    def test_policy_maps_cover_enums(self):
        conflict_enum=e.CORE['$defs']['Relation']['properties']['conflict_type']['enum']
        self.assertEqual(set(conflict_enum)-{'none'},set(e.POLICY['conflict_routes']))
        self.assertAlmostEqual(sum(e.POLICY['readiness_weights'].values()),1)

    def test_input_template_is_valid(self):
        e.validate_input(e.load_json(ROOT/'assets/input-template.json'))

    def test_runtime_has_no_network_or_process_client(self):
        tree=ast.parse((ROOT/'scripts/egcrs.py').read_text())
        imports=set()
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):imports.update(x.name.split('.')[0] for x in node.names)
            elif isinstance(node,ast.ImportFrom):imports.add((node.module or '').split('.')[0])
        self.assertFalse(imports&{'requests','urllib','http','socket','subprocess','anthropic','openai'})
        calls={n.func.id for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name)}
        self.assertFalse(calls&{'eval','exec'})


class InputIntegrityTests(unittest.TestCase):
    def test_requires_at_least_two_sources(self):
        data,_=fixture();data['responses']=data['responses'][:1]
        with self.assertRaises(e.SkillError):e.validate_input(data)

    def test_duplicate_source_ids_rejected(self):
        data,_=fixture();data['responses'][1]['id']=data['responses'][0]['id']
        with self.assertRaises(e.SkillError):e.validate_input(data)

    def test_extra_policy_field_rejected(self):
        data,_=fixture();data['policy']['ignore_evidence']=True
        with self.assertRaises(e.SkillError):e.validate_input(data)

    def test_candidate_id_reserved(self):
        data,_=fixture();data['responses'][0]['id']='CANDIDATE'
        with self.assertRaises(e.SkillError):e.validate_input(data)

    def test_bad_date_rejected(self):
        data,_=fixture();data['policy']['as_of']='2026-99-99'
        with self.assertRaises(e.SkillError):e.validate_input(data)

    def test_duplicate_json_key_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'x.json';p.write_text('{"a":1,"a":2}')
            with self.assertRaises(e.SkillError):e.load_json(p)

    def test_nonfinite_json_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            for value in ('NaN','Infinity','-Infinity','1e999'):
                with self.subTest(value=value):
                    p=Path(tmp)/'x.json';p.write_text('{"x":'+value+'}')
                    with self.assertRaises(e.SkillError):e.load_json(p)

    def test_input_snapshot_cannot_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)/'job';e.init_job(ROOT/'fixtures/complementary/input.json',work)
            data=e.load_json(work/'input.json');data['request']='changed'
            e.write_json(work/'input.json',data)
            with self.assertRaisesRegex(e.SkillError,'Immutable input'):e.load_job(work)

    def test_state_seal_detects_edit(self):
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)/'job';e.init_job(ROOT/'fixtures/complementary/input.json',work)
            state=e.load_json(work/'state.json');state['revision_round']=1
            e.write_json(work/'state.json',state)
            with self.assertRaisesRegex(e.SkillError,'Checkpoint changed'):e.load_job(work)

    def test_existing_job_directory_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(e.SkillError):e.init_job(ROOT/'fixtures/complementary/input.json',Path(tmp))

    def test_stale_submission_rejected(self):
        data,state,out=before('complementary','specify')
        with self.assertRaisesRegex(e.SkillError,'Stale'):e.advance(data,state,{'task_id':'wrong','output':out})

    def test_initial_contract_packet_has_no_responses(self):
        data,state,_=before('complementary','specify')
        packet=e.next_task(data,state)
        self.assertNotIn('responses',packet['inputs']);self.assertNotIn('units',packet['inputs'])

    def test_extraction_packet_scopes_one_source(self):
        data,state,_=before('complementary','extract')
        packet=e.next_task(data,state)
        self.assertEqual(packet['inputs']['source']['id'],'SRC1')
        self.assertNotIn('label',packet['inputs']['source'])
        self.assertNotIn(data['responses'][1]['text'],json.dumps(packet))

    def test_compose_packet_uses_plan_not_raw_responses(self):
        data,state,_=before('complementary','compose')
        packet=e.next_task(data,state)
        self.assertNotIn('responses',packet['inputs'])
        self.assertIn('plan',packet['inputs'])


class OntologyTests(unittest.TestCase):
    def test_weight_sum(self):
        data,state,out=before('complementary','specify');out['criteria'][0]['weight']=0.9
        with self.assertRaisesRegex(e.SkillError,'sum to 1'):e.validate_output(data,state,out)

    def test_wrong_source_extraction(self):
        data,state,out=before('complementary','extract');out['source_id']='SRC2'
        with self.assertRaises(e.SkillError):e.validate_output(data,state,out)

    def test_bad_quote_offsets(self):
        data,state,out=before('complementary','extract');out['units'][0]['provenance'][0]['start']=1
        with self.assertRaisesRegex(e.SkillError,'quote'):e.validate_output(data,state,out)

    def test_unicode_codepoint_offsets(self):
        data,state,out=before('complementary','extract')
        data['responses'][0]['text']='A 🧭 pilot.'
        out['units'][0]['provenance']=[{'source_id':'SRC1','start':2,'end':3,'quote':'🧭'}]
        e.validate_output(data,state,out)

    def test_dangling_requirement(self):
        data,state,out=before('complementary','extract');out['units'][0]['requirement_ids']=['MISSING']
        with self.assertRaisesRegex(e.SkillError,'dangling'):e.validate_output(data,state,out)

    def test_duplicate_unit_ids(self):
        data,state,out=before('complementary','extract');out['units'].append(copy.deepcopy(out['units'][0]))
        with self.assertRaisesRegex(e.SkillError,'Duplicate'):e.validate_output(data,state,out)

    def test_dependency_cycle(self):
        data,state,out=before('complementary','extract');out['units'][0]['dependency_ids']=['U1']
        with self.assertRaisesRegex(e.SkillError,'cycle'):e.validate_output(data,state,out)

    def test_cluster_omission(self):
        data,state,out=before('complementary','align');out['clusters'][0]['unit_ids']=['U1']
        with self.assertRaisesRegex(e.SkillError,'partition'):e.validate_output(data,state,out)

    def test_disconnected_n_way_graph(self):
        data,state,out=before('n_way','align');out['relations']=out['relations'][:1]
        with self.assertRaisesRegex(e.SkillError,'connected'):e.validate_output(data,state,out)

    def test_conflict_requires_type(self):
        data,state,out=before('factual_conflict','align');out['relations'][0]['conflict_type']='none'
        with self.assertRaisesRegex(e.SkillError,'conflict_type'):e.validate_output(data,state,out)

    def test_relation_self_loop(self):
        data,state,out=before('complementary','align');out['relations'][0]['right_id']='U1'
        with self.assertRaisesRegex(e.SkillError,'Self'):e.validate_output(data,state,out)

    def test_dispositions_do_not_overlap(self):
        data,state,out=before('complementary','resolve');out['disposition']['rejected_ids']=['U1']
        with self.assertRaisesRegex(e.SkillError,'Overlapping'):e.validate_output(data,state,out)

    def test_disposition_cannot_omit_unit(self):
        data,state,out=before('complementary','resolve');out['disposition']['accepted_ids']=['U1']
        with self.assertRaisesRegex(e.SkillError,'partition'):e.validate_output(data,state,out)

    def test_generated_origin_required(self):
        data,state,out=before('complementary','discover');out['new_units'][0]['origin']='response'
        with self.assertRaisesRegex(e.SkillError,'generated origin'):e.validate_output(data,state,out)

    def test_resolved_gap_requires_resolution_unit(self):
        data,state,out=before('complementary','discover');out['gaps'][0]['resolution_unit_ids']=[]
        with self.assertRaisesRegex(e.SkillError,'Resolved gap'):e.validate_output(data,state,out)


class EvidenceTests(unittest.TestCase):
    def test_unsupported_fact_cannot_be_accepted(self):
        data,state,out=before('factual_conflict','resolve');out['evidence']=[];out['evidence_links']=[]
        with self.assertRaisesRegex(e.SkillError,'Cannot accept'):e.validate_output(data,state,out)

    def test_shared_empirical_agreement_still_routes_to_evidence(self):
        data,state,_=before('factual_conflict','resolve')
        state['alignment']['relations'][0]['kind']='equivalent';state['alignment']['relations'][0]['conflict_type']='none'
        self.assertIn('evidence',e.route_cluster(data,state,state['alignment']['clusters'][0])['routes'])

    def test_false_context_quote_rejected(self):
        data,state,out=before('factual_conflict','resolve');out['evidence'][0]['excerpt']='The limit is 100.'
        with self.assertRaisesRegex(e.SkillError,'excerpt'):e.validate_output(data,state,out)

    def test_response_cannot_masquerade_as_context_evidence(self):
        data,state,out=before('factual_conflict','resolve');out['evidence'][0]['source_id']='SRC1'
        with self.assertRaisesRegex(e.SkillError,'context source'):e.validate_output(data,state,out)

    def test_stale_evidence_fails_acceptance(self):
        data,state,out=before('factual_conflict','resolve');out['evidence'][0]['quality']['freshness']='stale'
        with self.assertRaisesRegex(e.SkillError,'Cannot accept'):e.validate_output(data,state,out)

    def test_unclear_evidence_applicability_fails_acceptance(self):
        data,state,out=before('factual_conflict','resolve');out['evidence_links'][0]['applicability']='unclear'
        with self.assertRaisesRegex(e.SkillError,'Cannot accept'):e.validate_output(data,state,out)

    def test_direct_refutation_blocks_even_with_support(self):
        data,state,out=before('factual_conflict','resolve')
        row=copy.deepcopy(out['evidence_links'][0]);row['id']='L3';row['stance']='refutes';out['evidence_links'].append(row)
        with self.assertRaisesRegex(e.SkillError,'refuting'):e.validate_output(data,state,out)

    def test_retrieval_disallowed_in_provided_only(self):
        data,state,out=before('factual_conflict','resolve')
        ev=out['evidence'][0];ev['kind']='primary';ev['source_id']=None;ev['access']='retrieved';ev['uri']='https://example.invalid/spec';ev['retrieved_at']='2026-09-14T12:00:00Z'
        with self.assertRaisesRegex(e.SkillError,'provided_only'):e.validate_output(data,state,out)

    def test_unavailable_evidence_cannot_claim_retrieved(self):
        data,state,out=before('factual_conflict','resolve');out['evidence'][0]['kind']='unavailable';out['evidence'][0]['access']='retrieved'
        with self.assertRaisesRegex(e.SkillError,'Unavailable'):e.validate_output(data,state,out)

    def test_executable_uri_rejected(self):
        data,state,out=before('factual_conflict','resolve');out['evidence'][0]['uri']='javascript:alert(1)'
        with self.assertRaisesRegex(e.SkillError,'http'):e.validate_output(data,state,out)

    def test_false_calculation_rejected(self):
        data,state,out=before('shared_error','resolve');out['evidence'][0]['calculation']['result']=54
        with self.assertRaisesRegex(e.SkillError,'wrong result'):e.validate_output(data,state,out)

    def test_arithmetic_function_call_rejected(self):
        with self.assertRaises(e.SkillError):e.safe_calculate("__import__('os').system('echo bad')")

    def test_arithmetic_exponent_limit(self):
        with self.assertRaises(e.SkillError):e.safe_calculate('2 ** 10000')

    def test_valid_arithmetic(self):
        self.assertEqual(e.safe_calculate('7 * 8'),56)
        self.assertEqual(e.safe_calculate('-(2+3) / 2'),-2.5)

    def test_new_empirical_gap_fill_also_requires_evidence(self):
        data,state,out=before('complementary','discover');out['new_units'][0]['epistemic_type']='external_fact'
        with self.assertRaisesRegex(e.SkillError,'Cannot accept'):e.validate_output(data,state,out)

    def test_readiness_is_not_truth_gate(self):
        data,state,out=before('factual_conflict','resolve')
        for unit in e.units_of(state):unit['assessment'].update({'support_level':'strong','applicability':'direct','assumption_status':'established'})
        self.assertEqual(e.readiness(e.units_of(state)[0]['assessment']),1)
        out['evidence']=[];out['evidence_links']=[]
        with self.assertRaises(e.SkillError):e.validate_output(data,state,out)


class SynthesisAndReleaseTests(unittest.TestCase):
    def test_plan_cannot_drop_condition_uncertainty(self):
        data,state,out=before('tradeoff','plan');out['uncertainties_to_disclose']=[]
        with self.assertRaisesRegex(e.SkillError,'uncertainty'):e.validate_output(data,state,out)

    def test_plan_cannot_include_rejected_unit(self):
        data,state,out=before('factual_conflict','plan');out['included_unit_ids'].append('U2')
        with self.assertRaisesRegex(e.SkillError,'approved unit'):e.validate_output(data,state,out)

    def test_plan_dependency_closure(self):
        data,state,out=before('complementary','plan')
        state['discovery']['new_units'][0]['dependency_ids']=['U2']
        out['included_unit_ids'].remove('U2');out['sections'][0]['unit_ids'].remove('U2');out['excluded_units']=[{'unit_id':'U2','reason':'Intentionally omitted for this negative test.'}]
        with self.assertRaisesRegex(e.SkillError,'dependencies'):e.validate_output(data,state,out)

    def test_conditional_premise_cannot_yield_unconditional_plan(self):
        data,state,out=before('tradeoff','plan')
        u=copy.deepcopy(e.units_of(state)[-1]);u['id']='U4';u['dependency_ids']=['U3']
        state['discovery']['new_units']=[u];state['discovery']['disposition']['accepted_ids']=['U4']
        out['included_unit_ids'].append('U4');out['sections'][0]['unit_ids'].append('U4')
        with self.assertRaisesRegex(e.SkillError,'Conditional premises'):e.validate_output(data,state,out)

    def test_candidate_cannot_lose_conditional_flag(self):
        data,state,out=before('tradeoff','compose');out['sections'][0]['assertions'][0]['conditional']=False
        with self.assertRaisesRegex(e.SkillError,'qualification'):e.validate_output(data,state,out)

    def test_candidate_cannot_lose_uncertainty(self):
        data,state,out=before('tradeoff','compose');out['limitations']=[]
        with self.assertRaisesRegex(e.SkillError,'uncertainty'):e.validate_output(data,state,out)

    def test_candidate_cannot_render_judgment_as_fact(self):
        data,state,out=before('complementary','compose');out['sections'][0]['assertions'][0]['kind']='fact'
        with self.assertRaisesRegex(e.SkillError,'Judgment'):e.validate_output(data,state,out)

    def test_candidate_assertion_span_must_be_present(self):
        data,state,out=before('complementary','compose');out['sections'][0]['assertions'][0]['text']='Not present'
        with self.assertRaisesRegex(e.SkillError,'occur exactly'):e.validate_output(data,state,out)

    def test_candidate_cannot_cite_unknown_evidence(self):
        data,state,out=before('factual_conflict','compose');out['sections'][0]['assertions'][0]['evidence_ids']=['E999']
        with self.assertRaisesRegex(e.SkillError,'dangling'):e.validate_output(data,state,out)

    def test_candidate_cannot_hide_unknown_inline_citation(self):
        data,state,out=before('complementary','compose');out['sections'][0]['text']+=' [E999]'
        with self.assertRaisesRegex(e.SkillError,'inline citation'):e.validate_output(data,state,out)

    def test_candidate_requires_fact_citation(self):
        data,state,out=before('factual_conflict','compose');out['sections'][0]['assertions'][0]['evidence_ids']=[]
        with self.assertRaisesRegex(e.SkillError,'supporting citation'):e.validate_output(data,state,out)

    def test_review_must_cover_all_checks(self):
        data,state,out=before('complementary','critique');out['checks']=out['checks'][:-1]
        with self.assertRaises(e.SkillError):e.validate_output(data,state,out)

    def test_review_must_score_every_source(self):
        data,state,out=before('n_way','critique');out['scores']=out['scores'][:-1]
        with self.assertRaisesRegex(e.SkillError,'score every'):e.validate_output(data,state,out)

    def test_review_cannot_claim_fake_isolation(self):
        data,state,out=before('complementary','critique');out['reviewer_context']='isolated_context'
        with self.assertRaisesRegex(e.SkillError,'stronger independence'):e.validate_output(data,state,out)

    def test_must_cannot_be_waived_by_not_applicable(self):
        data,state,out=before('complementary','critique');out['coverage'][0]['status']='not_applicable'
        state['review']=out;report=e.release_report(data,state)
        self.assertEqual(report['release_status'],'needs_review')

    def test_critical_regression_blocks_despite_higher_total(self):
        data,state,out=before('complementary','critique')
        for row in out['scores']:
            row['score']=3 if row['criterion_id']=='Q1' else 0
            if row['candidate_id']=='CANDIDATE':row['score']=2 if row['criterion_id']=='Q1' else 4
        state['review']=out;report=e.release_report(data,state)
        self.assertGreater(report['scores']['CANDIDATE'],report['scores']['SRC1'])
        self.assertEqual(report['critical_regressions'],['Q1'])
        self.assertEqual(report['release_status'],'needs_review')

    def test_rigorous_mode_blocks_same_context_critic(self):
        data,state=finished('complementary');data['policy']['mode']='rigorous'
        self.assertEqual(e.release_report(data,state)['release_status'],'needs_review')

    def test_high_stakes_critical_condition_requires_review(self):
        data,state=finished('tradeoff');data['policy']['stakes']='high'
        e.units_of(state)[-1]['importance']='critical'
        self.assertEqual(e.release_report(data,state)['release_status'],'needs_review')

    def test_no_gain_does_not_force_improvement(self):
        data,state=finished('no_gain');report=e.release_report(data,state)
        self.assertEqual(report['improvement'],'no_material_gain')
        self.assertFalse(report['blocking_issues'])

    def test_unresolved_critical_fact_stays_provisional(self):
        data,state=finished('unresolved_evidence');report=e.release_report(data,state)
        self.assertEqual(report['release_status'],'needs_review')
        self.assertTrue(any('unresolved' in x for x in report['blocking_issues']))

    def test_revision_loop_is_bounded(self):
        data,state,out=before('complementary','critique')
        out['checks'][0]['status']='fail';out['revision_instructions']=['Repair the explicit coverage regression.']
        pl=copy.deepcopy(state['plan']);ca=copy.deepcopy(state['candidate'])
        for iteration in range(3):
            state=e.advance(data,state,{'task_id':e.task_id(state),'output':out})
            if iteration<2:
                self.assertEqual(state['stage'],'plan')
                state=e.advance(data,state,{'task_id':e.task_id(state),'output':pl})
                state=e.advance(data,state,{'task_id':e.task_id(state),'output':ca})
        self.assertEqual(state['stage'],'done');self.assertEqual(state['status'],'needs_review')
        self.assertEqual(state['revision_round'],2);self.assertEqual(len(state['history']),2)

    def test_strict_improvement_needs_concrete_gain(self):
        data,state=finished('complementary');state['review']['material_improvements']=[]
        self.assertEqual(e.release_report(data,state)['improvement'],'not_established')

    def test_same_context_review_is_disclosed(self):
        data,state=finished('complementary');report=e.release_report(data,state)
        self.assertEqual(report['release_status'],'completed_qualified')
        self.assertTrue(any('not an independent' in x for x in report['qualifications']))

    def test_export_refuses_existing_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)/'job';e.run_demo('complementary',work)
            with self.assertRaises(e.SkillError):e.export_job(work,work/'output')

    def test_schema_retry_budget_is_bounded(self):
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)/'job';e.init_job(ROOT/'fixtures/complementary/input.json',work)
            p=Path(tmp)/'bad.json';e.write_json(p,{'task_id':'wrong','output':{}})
            for _ in range(3):
                with self.assertRaises(e.SkillError):e.submit(work,p)
            with self.assertRaisesRegex(e.SkillError,'budget exhausted'):e.submit(work,p)



class AdditionalGuardTests(unittest.TestCase):
    def test_every_conflict_type_has_executable_route(self):
        for conflict,route in e.POLICY['conflict_routes'].items():
            with self.subTest(conflict=conflict):
                data,state,_=before('factual_conflict','resolve')
                state['alignment']['relations'][0]['conflict_type']=conflict
                result=e.route_cluster(data,state,state['alignment']['clusters'][0])
                self.assertIn(route,result['routes'])

    def test_tentative_alignment_adds_normalization(self):
        data,state,_=before('complementary','resolve')
        state['alignment']['relations'][0]['certainty']='tentative'
        self.assertIn('normalize',e.route_cluster(data,state,state['alignment']['clusters'][0])['routes'])

    def test_known_contradictions_cannot_both_be_accepted(self):
        data,state,out=before('complementary','resolve')
        state['alignment']['relations'][0].update({'kind':'contradicts','conflict_type':'logical'})
        with self.assertRaisesRegex(e.SkillError,'Contradictory'):e.validate_output(data,state,out)

    def test_rejected_unit_cannot_close_a_gap(self):
        data,state,out=before('complementary','discover')
        out['disposition']['accepted_ids']=[];out['disposition']['rejected_ids']=['U3']
        with self.assertRaisesRegex(e.SkillError,'gap cannot be resolved'):e.validate_output(data,state,out)

    def test_critical_unverified_assumption_requires_high_stakes_review(self):
        data,state=finished('complementary');data['policy']['stakes']='high'
        state['contract']['assumptions']=[{'id':'AS1','statement':'The pilot environment is representative.','status':'unverified','importance':'critical'}]
        e.units_of(state)[0]['assumption_ids']=['AS1']
        report=e.release_report(data,state)
        self.assertEqual(report['release_status'],'needs_review')
        self.assertTrue(any('AS1' in x for x in report['blocking_issues']))

    def test_contradicted_assumption_blocks_release(self):
        data,state=finished('complementary')
        state['contract']['assumptions']=[{'id':'AS1','statement':'The necessary approval exists.','status':'contradicted','importance':'high'}]
        e.units_of(state)[0]['assumption_ids']=['AS1']
        self.assertEqual(e.release_report(data,state)['release_status'],'needs_review')

    def test_evidence_citation_prefix_is_enforced(self):
        data,state,out=before('factual_conflict','resolve')
        out['evidence'][0]['id']='FAKE'
        with self.assertRaises(e.SkillError):e.validate_output(data,state,out)

    def test_declared_real_isolated_review_can_complete(self):
        data,state=finished('complementary')
        data['policy']['critic_context']='isolated_context'
        state['review'].update({'reviewer_context':'isolated_context','identity_blinded':True,'order_swapped':True})
        self.assertEqual(e.release_report(data,state)['release_status'],'completed')

    def test_live_eval_cases_are_explicitly_not_run(self):
        live=e.load_json(ROOT/'tests/live-evals.json')
        self.assertEqual(len(live['behavior_cases']),9)
        self.assertTrue(all(row['evaluation_status']=='not_run' for row in live['behavior_cases']))

    def test_external_fact_acceptance_requires_accessed_source(self):
        data,state,out=before('factual_conflict','resolve');data['policy']['research']='allowed'
        state['extractions'][0]['units'][0]['epistemic_type']='external_fact'
        ev=out['evidence'][0]
        ev.update({'kind':'official_documentation','source_id':None,'uri':'https://example.invalid/spec','access':'retrieved','retrieved_at':'2026-09-14T12:00:00Z'})
        e.validate_output(data,state,out)
        ev['access']='not_accessed';ev['quality']['freshness']='unknown'
        with self.assertRaisesRegex(e.SkillError,'Cannot accept'):e.validate_output(data,state,out)

    def test_evidence_budget_is_enforced(self):
        data,state,out=before('factual_conflict','resolve');data['policy']['max_evidence_items']=0
        with self.assertRaisesRegex(e.SkillError,'Evidence budget'):e.validate_output(data,state,out)

    def test_unit_budget_is_enforced(self):
        data,state,out=before('prompt_injection','extract');data['policy']['max_units_per_source']=1
        with self.assertRaisesRegex(e.SkillError,'Unit budget'):e.validate_output(data,state,out)


class FixtureReplayTests(unittest.TestCase):
    """Methods are installed per fixture so runner counts every complete replay."""


def make_replay_test(name):
    def test(self):
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)/'job'
            result=e.run_demo(name,work)
            golden=ROOT/'fixtures'/name/'expected'
            e.validate_schema('ResolvedKnowledge',e.load_json(work/'output/resolved-knowledge.json'))
            self.assertEqual(e.load_json(work/'output/validation-report.json'),e.load_json(golden/'validation-report.json'))
            self.assertEqual((work/'output/synthesis.md').read_text(),(golden/'synthesis.md').read_text())
            self.assertEqual(result['files'],['candidate.json','decision-ledger.md','resolved-knowledge.json','run-state.json','synthesis.md','uncertainties.md','validation-report.json'])
            data,steps=fixture(name);state=e.initial_state(data);routes=[]
            for step in steps:
                packet=e.next_task(data,state)
                e.Draft202012Validator(packet['output_schema']).validate({'task_id':packet['task_id'],'output':step['output']})
                if step['stage']=='resolve':routes.append(packet['inputs']['route']['routes'])
                state=e.advance(data,state,{'task_id':e.task_id(state),'output':step['output']})
            expected=e.load_json(ROOT/'fixtures'/name/'expectations.json')
            self.assertEqual(routes,expected['expected_routes'])
    return test

for folder in sorted((ROOT/'fixtures').iterdir()):
    if (folder/'input.json').exists():
        setattr(FixtureReplayTests,'test_replay_'+folder.name,make_replay_test(folder.name))

if __name__=='__main__':unittest.main(verbosity=2)
