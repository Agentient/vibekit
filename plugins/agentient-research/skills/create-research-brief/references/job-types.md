# Research Job Types

The 17 kinds of research job this skill designs briefs for. Each record says what decision the job feeds, how to collect, how to merge, what to deliver, and when the result goes stale.

Use this file at Phase 1, step 2. Name the job type first. Then take the collection mode, leg roles, merge mode, verification target, deliverable and quality gates from its record. The user can override any field.

Records name **leg roles and source classes**, never apps or models. Which app runs which role lives in one place: [tool-operating-profiles.md](tool-operating-profiles.md) §4a. When a tool changes, update that table, not these records.

## How to pick the job type

1. Read the request for the trigger phrases in each record. If one record matches, use it.
2. If two match, the request usually spans two jobs in sequence (see the map below). Run the earlier one first, or ask the user which decision is live now.
3. If none match, or the request has no decision behind it, ask: "What will you decide with this?" A job with no decision is not run. Write the answer into the brief.
4. State the chosen job type and its one-line decision at the top of the brief, so the user can correct it before running anything.

## Shared terms

| Term | Meaning |
|---|---|
| SINGLE | One leg. Default for S effort. Can run inside Claude Code with web search, so the whole job happens in one session |
| DUAL | Two legs, then one judge merges. Default for M effort |
| FULL | Three legs, then one judge merges. For L effort or contested topics |
| PRIMARY | People are the source: interviews, surveys, the user's own data |
| HYPOTHESIS_FIRST | The brief states the expected answer and asks the legs to break it |
| AUDIT | A verdict per claim against a pinned claim table. Evidence or abstain |
| Effort S / M / L | S = one session. M = about a day. L = several days or needs people |
| Leg roles | breadth (cover the space), depth (reason through it), recency (what changed lately), status (official state: GA, pricing, SLA), verifier (check claims against official sources), interviewer (a person) |
| Source class | official, practitioner, analyst, all, human. Legs should differ by source class before they differ by model |
| Judge | The one model that merges. Always a fresh context: a new chat, or a fresh subagent in Claude Code. Never the thread that ran a leg. Scores its own vendor's leg last |
| Verification | Before writing, the judge fetches live sources for the top N load-bearing claims. The brief states N |
| Load-bearing claim | A claim the decision rests on. It gets a confidence label, a source and a stale-by date |
| Claim ledger | The list of load-bearing claims with source, date, confidence and stale-by |
| Restrict to named domains | Write the allowed domains into the prompt as source tiers ("use only these; flag anything else"). Do not rely on an app's site-scoping control unless tool-operating-profiles.md confirms it exists today |
| Merge modes | See [consolidation.md](consolidation.md). The judge reasons through each leg on the rubric before any verdict. Formatting is not a quality signal. Length and leg order carry no weight |

## Rules that apply to every job type

| Rule | Why |
|---|---|
| Choose SINGLE, DUAL or FULL by the cost of reversing the decision, not by interest | Cost grows with legs. Value grows with stakes |
| Make legs differ by source class first. Use both source class and approach for L effort | Different evidence pools reduce shared bias more than different models do |
| Legs cover; they do not argue | Collection is complementary. The merge is where conflict is handled |
| Merge adversarially when the topic is contested or all legs agree | Agreement across models is not evidence. It can be shared bias |
| L-effort jobs get a merge audit: a second vendor attacks the merged report | Cheaper than a blind second pass, and catches judge bias |
| Panels of personas help design the questions, run differentiated legs, or red-team the result. They never do the merge | A committee merging adds noise. One judge with verification is better |
| Every job ends with three decision-log fields: decision, prediction, revisit date | Without them, nobody can later check whether the research held up |
| A person reviews anything that feeds an irreversible decision. Legal reviews compliance work | Models are not accountable |
| Write outputs to the project's `research/` folder and append the decision-log fields to `research/decisions.md` | One place to find past research and decisions |

## When the optional and later job types run

| Job type | Run it as its own job when |
|---|---|
| pricing-research | A price or packaging change is the live decision. Otherwise it is absorbed by competitive-intelligence and market-research |
| domain-finding-refresh | A brief older than its half-life is about to be cited again. Needs claim ledgers from earlier jobs |
| disconfirmation | Before any commitment that costs more than a week to reverse. Otherwise it is one sub-question in a leg's prompt |
| outcome-retrospective | Once `research/decisions.md` has five or more entries. Then quarterly |

## Sequence map

```
compliance-requirements --constrains--> every other job

market-research -> landscape-mapping -> comparative-evaluation -> implementation-pattern -> best-practices-pitfalls -> tool-fact-audit
      |                  |                                                                                             |
      |                  +-> competitive-intelligence                                                  domain-finding-refresh
      |                                                                                                                |
      +-> user-research-secondary -> primary-user-research -> pricing-research                                         |
                                                                                                                       |
economic-analysis -> comparative-evaluation                                                                            |
process-methodology-research -> strategic-novel                                                                        |
                                                                                                                       |
[any expensive decision] -> disconfirmation -> outcome-retrospective <-------------------------------------------------+
```

## Index

| Job type | Effort | Collection | Merge mode | Decision it feeds |
|---|---|---|---|---|
| landscape-mapping | M | DUAL | breadth_first | What options exist, and which ones make the shortlist |
| comparative-evaluation | L | FULL | adversarial | Which option to select, and under what conditions the choice flips |
| implementation-pattern | M | DUAL | depth_first | How to build or deploy the selected option so it survives production |
| best-practices-pitfalls | M | DUAL | depth_first | How to use a named technology without repeating known failures |
| competitive-intelligence | M | DUAL | adversarial | How to position and differentiate, and what a better-funded competitor copies in a month |
| market-research | M | DUAL | confidence_weighted | Which segment to target, at what price band, through which channel |
| user-research-secondary | M | DUAL | gap_driven | Which pains to target and what the interview guide should ask |
| primary-user-research | L | PRIMARY | gap_driven | Whether the pain and the willingness to pay are real; build, change ICP, or stop |
| economic-analysis | S | SINGLE | confidence_weighted | Whether the option is affordable and where the cost drivers are |
| compliance-requirements | M | DUAL | confidence_weighted | What constrains every other option before any option is chosen |
| pricing-research | S | DUAL | adversarial | Price point and packaging to test |
| process-methodology-research | M | DUAL | depth_first | Which method to adopt or adapt, and whether the familiar one actually fits |
| strategic-novel | L | FULL | adversarial | A reasoning methodology or knowledge base for an agent, or a capability no existing source describes |
| tool-fact-audit | S | AUDIT | per_claim_verdict | Whether the pinned facts in the user's skills are still true |
| domain-finding-refresh | S | AUDIT | per_claim_verdict | Whether a past finding can be reused or must be re-run |
| disconfirmation | S | HYPOTHESIS_FIRST | premortem | Whether to stop, before an irreversible commitment |
| outcome-retrospective | S | PRIMARY | none | Whether this research process improves decisions, and which parts of it to change |

## Records

### landscape-mapping

**Landscape Mapping.** Also called: ecosystem scan; vendor longlist; who's out there; domain sweep.

| Field | Value |
|---|---|
| Decision it feeds | What options exist, and which ones make the shortlist |
| Effort | M |
| Triggers | map the space; who are the players; what's out there; sweep the <domain> stack / research question names a category, not named options |
| Required inputs | bounded domain; inclusion and exclusion criteria |
| Optional inputs | target segments from market-research; scale expectations; known players to seed |
| Key questions | Who exists in this bounded domain, by category; What categories are they in, and is the taxonomy MECE; Where is the white space; What is each player's scale and stage |
| Sources | Tier 1: vendor sites; product docs; filings. Tier 2: GitHub; product directories; changelogs. Tier 3: analyst market maps; review aggregators. Excluded: single-listicle blog posts as sole evidence |
| Collection | DUAL. Legs: breadth (analyst), breadth (practitioner), verifier (official). Differ by: source_class. Restrict to named domains: no |
| Merge | breadth_first. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | existence and category of every shortlisted entry |
| Deliverable | Player inventory with taxonomy and white-space map. Format: table, one row per player, URL and date per row. Confidence tiers: yes. Claim ledger: no |
| Quality gates | Domain is bounded in one sentence before the run starts; Every entry has a URL and a checked date; Coverage cross-checked against a second directory; miss rate stated; Taxonomy categories are MECE or the overlap is named |
| Decision artifact | Shortlist with inclusion criteria, filed with the successor comparative-evaluation |
| Decay | 3 months for AI tooling, 12 months for mature categories. Revisit when: before any comparative-evaluation reuses the shortlist |
| Before / after / constrained by | market-research / comparative-evaluation; competitive-intelligence / compliance-requirements |
| Anti-patterns | Unbounded domain ("map everything in AI"); {'Confused with competitive-intelligence': 'landscape discovers the universe; CI analyzes known players'}; Going deep on one player mid-landscape |

### comparative-evaluation

**Comparative Evaluation.** Also called: vendor assessment; build vs buy; platform comparison; decision matrix; trade-off analysis.

| Field | Value |
|---|---|
| Decision it feeds | Which option to select, and under what conditions the choice flips |
| Effort | L |
| Triggers | compare X vs Y; which should we choose; evaluate the options; selection criteria / should I go with X or Y; what are the trade-offs |
| Required inputs | shortlist of named options; weighted criteria agreed before scoring; hard constraints |
| Optional inputs | TCO bounds from economic-analysis; existing architecture; migration horizon |
| Key questions | How do the options score on the weighted criteria; What hidden dependencies or second-order effects come with each; Where does the recommendation flip if weights shift; Under what conditions is the runner-up the better choice; What does it cost to reverse the choice in 12 months |
| Sources | Tier 1: vendor docs; SLA pages; pricing pages; release notes; GA status pages. Tier 2: reference customer accounts; GitHub issues; post-mortems. Tier 3: analyst quadrants; benchmark sites. Excluded: vendor marketing claims without a doc page behind them |
| Collection | FULL. Legs: depth (all), breadth (analyst), status (official). Differ by: both. Restrict to named domains: yes |
| Merge | adversarial. Blind two-pass: when_reversal_cost_high. Merge audit: yes. Human review: the user |
| Verification | top 10 load-bearing claims (GA status, SLA, pricing, region and compliance constraints) |
| Deliverable | Weighted matrix with per-cell source and confidence, sensitivity analysis, flip conditions, disagreement register. Format: table plus short narrative. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Weights fixed and written before any option is scored; Every matrix cell has a source and a confidence label; Disagreement register lists every place the legs differed and how it was settled; Sensitivity run on the top three weights; No unanimous claim on a contested topic passes without the false-confidence audit; The favored option's risks are written at the same depth as the alternatives' risks |
| Decision artifact | Architecture decision record plus a decisions.md entry |
| Decay | 3 to 6 months. Revisit when: vendor GA or pricing change on any shortlisted option; revisit_date in decision log |
| Before / after / constrained by | landscape-mapping; compliance-requirements; economic-analysis / implementation-pattern; disconfirmation / compliance-requirements |
| Anti-patterns | Scoring before weighting; Hopeful language on the favorite, detailed risks on the rest; Treating a reversible choice as irreversible (or the reverse) |

### implementation-pattern

**Implementation Pattern.** Also called: reference architecture; how to deploy; deployment playbook; production-grade guide.

| Field | Value |
|---|---|
| Decision it feeds | How to build or deploy the selected option so it survives production |
| Effort | M |
| Triggers | how do I deploy; reference architecture for; production-grade; design pattern for / we've picked X, now what; request names a chosen technology plus a constraint |
| Required inputs | selected option and version; target constraints (scale; latency; offline; compliance); existing architecture |
| Optional inputs | migration path; team skills; budget ceiling |
| Key questions | What is the canonical pattern the vendor and practitioners converge on; What deployment topology fits the constraints; What are the known failure modes and how are they detected; What does day-2 operation look like; What is the migration or rollback path |
| Sources | Tier 1: official reference architectures; SDK docs; release notes. Tier 2: GitHub reference implementations; post-mortems; conference talks. Tier 3: blog walkthroughs. Excluded: walkthroughs older than the current major version |
| Collection | DUAL. Legs: depth (official), breadth (practitioner). Differ by: source_class. Restrict to named domains: no |
| Merge | depth_first. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | version pins and any claim of production use |
| Deliverable | Pattern catalog with reference architecture, failure-mode table, and ops notes. Format: C4 Container view (D2) plus tables. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Every pattern names a production example or is tagged untested; Versions pinned; anything unpinned is flagged; Pattern checked against every stated constraint, pass or fail listed |
| Decision artifact | Design section of the architecture document, or an ADR appendix |
| Decay | 3 months for AI SDKs, 12 months for infrastructure. Revisit when: major version release of the selected option |
| Before / after / constrained by | comparative-evaluation / best-practices-pitfalls / compliance-requirements |
| Anti-patterns | Pattern lifted from docs with no production evidence; Architecture drawn before constraints are listed |

### best-practices-pitfalls

**Best Practices and Pitfalls.** Also called: tech research brief; gotchas; tips and tricks; four-facet brief.

| Field | Value |
|---|---|
| Decision it feeds | How to use a named technology without repeating known failures |
| Effort | M |
| Triggers | pitfalls with; gotchas; best practices for; what does the vendor warn against / request names a technology and a use case; no selection decision pending |
| Required inputs | technology and version; use case; technology family (for the 8-dimension framework) |
| Optional inputs | known incidents; team experience level |
| Key questions | What does the vendor officially recommend and warn against; What are the known limitations and their workarounds; What failures do practitioners report most, and why; Which anti-patterns look reasonable but are not |
| Sources | Tier 1: official docs; release notes; vendor advisories. Tier 2: GitHub issues; Stack Overflow; practitioner forums. Tier 3: blog posts. Excluded: community claims that contradict current docs without a version cited |
| Collection | DUAL. Legs: depth (official), breadth (practitioner). Differ by: source_class. Restrict to named domains: no |
| Merge | depth_first. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | any limitation or status claim that changes a design choice |
| Deliverable | Four-facet brief (vendor guidance, best practices, limitations plus workarounds, pitfalls), each item dated and sourced. Format: four tables. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Every item carries a date, a version, and a tier tag; Unverifiable community claims are flagged, not dropped and not asserted; Workaround listed for every limitation, or "none known" stated |
| Decision artifact | Guardrail list, consumed by the architecture document or by agent rules files |
| Decay | 3 months. Revisit when: release notes for the pinned version's successor |
| Before / after / constrained by | implementation-pattern / tool-fact-audit / none |
| Anti-patterns | Treating a forum claim as a vendor position; Best practices for the wrong version |

### competitive-intelligence

**Competitive Intelligence.** Also called: feature gap analysis; positioning research; battlecard; competitor teardown.

| Field | Value |
|---|---|
| Decision it feeds | How to position and differentiate, and what a better-funded competitor copies in a month |
| Effort | M |
| Triggers | what do competitors; feature gap; how does X position; teardown / request names competitors by name |
| Required inputs | named competitors; own feature list; positioning hypothesis |
| Optional inputs | pricing model; target segment; own moat claim |
| Key questions | What does each competitor actually ship, versus what it claims; How does each position, price, and go to market; Where are the feature gaps in both directions; What are their visible weaknesses (reviews, churn signals, support load); Which of our advantages are data, workflow, distribution, trust, switching cost, or only speed |
| Sources | Tier 1: competitor docs; changelogs; pricing pages; terms. Tier 2: review sites; community threads; job postings; support forums. Tier 3: analyst coverage; press. Excluded: competitor marketing copy as capability evidence |
| Collection | DUAL. Legs: status (official), breadth (practitioner), verifier (all). Differ by: source_class. Restrict to named domains: yes |
| Merge | adversarial. Blind two-pass: never. Merge audit: no. Human review: the user |
| Verification | every claimed capability against the competitor's docs or changelog |
| Deliverable | Battlecard, feature-gap matrix, moat assessment. Format: tables. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Every capability claim traces to a competitor primary source or a dated review; Moat classified by type; "speed only" is stated when true; Each gap tagged copyable-in-a-month or not, with reason |
| Decision artifact | Positioning decision or roadmap entry, filed in the project's research/ folder |
| Decay | 1 to 3 months. Revisit when: competitor launch, pricing change, or funding event |
| Before / after / constrained by | landscape-mapping / pricing-research; disconfirmation / none |
| Anti-patterns | Marketing copy treated as shipped capability; Comparing against competitors' roadmaps instead of their products |

### market-research

**Market Research.** Also called: market sizing; adoption research; segmentation; buying behavior.

| Field | Value |
|---|---|
| Decision it feeds | Which segment to target, at what price band, through which channel |
| Effort | M |
| Triggers | market size; TAM; adoption rate; willingness to pay; who buys / request asks about a population of buyers; not a product |
| Required inputs | segment hypothesis; product category; geography |
| Optional inputs | own usage data; prior interviews |
| Key questions | How large is the segment and how fast is it changing; How do buyers in it discover, evaluate, buy, and churn; What do they pay today and for what; How do sub-segments differ (solo vs co-founded, technical vs not, bootstrapped vs funded) |
| Sources | Tier 1: filings; government statistics. Tier 2: SaaS benchmark reports (OpenView; Paddle; ChartMogul); founder community surveys. Tier 3: analyst estimates; press. Excluded: single-vendor "state of" reports as sole basis for a number |
| Collection | DUAL. Legs: breadth (analyst), depth (all). Differ by: approach. Restrict to named domains: no |
| Merge | confidence_weighted. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | every sizing number and benchmark figure |
| Deliverable | Sizing model with ranges, segment profiles, buying-behavior brief. Format: tables plus assumption register. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Every number has source, year, and method; Ranges, not point estimates; Reference class named for any prediction; "no published base rate found" stated when true |
| Decision artifact | ICP definition and pricing hypothesis, filed in the project's research/ folder |
| Decay | 6 to 12 months. Revisit when: annual benchmark report releases |
| Before / after / constrained by | none / landscape-mapping; user-research-secondary; pricing-research / none |
| Anti-patterns | Point estimate from one analyst; Sizing the category instead of the reachable segment |

### user-research-secondary

**User Research (Secondary).** Also called: pain points research; persona research; JTBD from sources.

| Field | Value |
|---|---|
| Decision it feeds | Which pains to target and what the interview guide should ask |
| Effort | M |
| Triggers | pain points; persona; jobs to be done; what do <users> struggle with / request about a user population's experience with no interview data attached |
| Required inputs | target user definition; product hypothesis |
| Optional inputs | prior interview notes; support tickets |
| Key questions | What pains recur, with what frequency and severity; How do users cope today; Which unmet needs map to the product hypothesis; What does the literature say that the communities do not, and the reverse |
| Sources | Tier 1: own interview notes; own usage data. Tier 2: founder communities; support forums; review sites. Tier 3: academic research; industry reports. Excluded: none |
| Collection | DUAL. Legs: breadth (practitioner), depth (analyst). Differ by: source_class. Restrict to named domains: no |
| Merge | gap_driven. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | frequency and severity claims |
| Deliverable | Pain cluster map, draft personas marked unvalidated, JTBD list, interview guide. Format: tables plus interview guide. Confidence tiers: yes. Claim ledger: no |
| Quality gates | Every pain has frequency and severity evidence; Every persona is tagged secondary-only until primary confirms it; Interview guide produced as an output, not a follow-up |
| Decision artifact | Interview guide (input to primary-user-research); messaging hypothesis |
| Decay | 12 months. Revisit when: primary-user-research results contradict it |
| Before / after / constrained by | market-research / primary-user-research / none |
| Anti-patterns | Shipping a persona from secondary data only; Reflecting the product hypothesis back as a finding |

### primary-user-research

**Primary User Research.** Also called: interviews; talk to users; validation; discovery calls.

| Field | Value |
|---|---|
| Decision it feeds | Whether the pain and the willingness to pay are real; build, change ICP, or stop |
| Effort | L |
| Triggers | interview; talk to users; validate; what did they say / a secondary finding is load-bearing for a build decision |
| Required inputs | interview guide from user-research-secondary; recruited participants; capture template |
| Optional inputs | prior secondary findings for the gap merge |
| Key questions | What hurts most, in the user's words; What do they do about it now; What contradicts the secondary research; Would they pay, and what did they say when asked |
| Sources | Tier 1: interview transcripts or same-day notes. Tier 2: own product usage data. Tier 3: none. Excluded: recollection older than 48 hours without a flag |
| Collection | PRIMARY. Legs: interviewer (human), depth (all). Differ by: none. Restrict to named domains: no |
| Merge | gap_driven. Blind two-pass: never. Merge audit: no. Human review: the user |
| Verification | none (primary source) |
| Deliverable | Interview synthesis with quotes, frequency table, contradiction register against secondary. Format: tables; n stated on every count. Confidence tiers: yes. Claim ledger: no |
| Quality gates | Every interview written up within 48 hours or flagged as recall; n stated; Contradictions with secondary listed, not smoothed over; Leading questions identified and their answers down-weighted |
| Decision artifact | Build, no-build, or ICP change; decision-log entry with revisit date |
| Decay | 6 months. Revisit when: product or ICP change |
| Before / after / constrained by | user-research-secondary / pricing-research; disconfirmation / none |
| Anti-patterns | Interviews run and never written up; Polished secondary artifact standing in for this job |

### economic-analysis

**Economic Analysis.** Also called: TCO; ROI; cost-benefit; cost model.

| Field | Value |
|---|---|
| Decision it feeds | Whether the option is affordable and where the cost drivers are |
| Effort | S |
| Triggers | TCO; ROI; what does it cost; cost of running X at scale / comparative-evaluation has a cost criterion above 20 percent weight |
| Required inputs | option set; volume assumptions; horizon; labor rates |
| Optional inputs | own telemetry; existing contracts |
| Key questions | What does each option cost over the horizon at the stated volumes; Which three assumptions move the total most; What hidden costs (egress, support tier, migration, training) are missing from list price |
| Sources | Tier 1: vendor pricing pages; contracts; own telemetry. Tier 2: vendor calculators; reference customer disclosures. Tier 3: analyst TCO studies. Excluded: undated price quotes |
| Collection | SINGLE. Legs: status (official), depth (all). Differ by: approach. Restrict to named domains: yes |
| Merge | confidence_weighted. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | every unit price, dated, with URL |
| Deliverable | Cost model with sensitivity on top three drivers and an assumption register. Format: xlsx when the user will edit it; table otherwise. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Every price dated with a URL; Assumption register complete; Sensitivity run on the top three drivers; No invented percentages; unknowns stated as unknown |
| Decision artifact | ADR cost section, or budget line |
| Decay | 1 to 3 months for pricing. Revisit when: vendor pricing change |
| Before / after / constrained by | none / comparative-evaluation / none |
| Anti-patterns | List price as TCO; Point estimate with no sensitivity |

### compliance-requirements

**Compliance and Requirements.** Also called: regulatory research; control mapping; governance frameworks; crosswalk.

| Field | Value |
|---|---|
| Decision it feeds | What constrains every other option before any option is chosen |
| Effort | M |
| Triggers | NIST AI RMF; ISO 42001; EU AI Act; GDPR; SOC 2; control mapping; what are we required to / request involves personal data; regulated jurisdiction; or audit |
| Required inputs | jurisdictions; data classes; existing control catalog |
| Optional inputs | prior crosswalks; legal opinions already held |
| Key questions | Which requirements apply, by clause; Which existing controls satisfy them and which do not; Where does a governance requirement get mistaken for a testable control; What is still an open legal question |
| Sources | Tier 1: regulator text; standards body publications; official crosswalks. Tier 2: law firm client alerts; auditor guidance. Tier 3: vendor compliance whitepapers. Excluded: vendor claims of compliance without a certificate or audit letter |
| Collection | DUAL. Legs: depth (official), status (official). Differ by: approach. Restrict to named domains: yes |
| Merge | confidence_weighted. Blind two-pass: never. Merge audit: yes. Human review: legal |
| Verification | every crosswalk mapping; crosswalk false confidence is the top verification priority |
| Deliverable | Requirement register with clause citations, control crosswalk tagged verified or inferred, open-questions list. Format: tables. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Every requirement cites its clause; Every crosswalk cell tagged verified or inferred; Governance requirements and testable controls kept in separate columns; Human legal review before any downstream use |
| Decision artifact | Constraint list consumed by every other job type; security and legal sign-off record |
| Decay | until the regulation or standard changes. Revisit when: regulatory change, new jurisdiction, new data class |
| Before / after / constrained by | none / all / none |
| Anti-patterns | Conflating a governance requirement with a testable control; Vendor whitepaper as evidence of compliance |

### pricing-research

**Pricing Research.** Also called: packaging; price point; what should I charge.

| Field | Value |
|---|---|
| Decision it feeds | Price point and packaging to test |
| Effort | S |
| Triggers | pricing; packaging; what should I charge; tiering / a launch or plan change is scheduled |
| Required inputs | competitor prices from competitive-intelligence; WTP evidence from primary-user-research; cost floor from economic-analysis |
| Optional inputs | SaaS pricing benchmarks |
| Key questions | What anchors exist in the buyer's head; What did users say when asked to pay; Which packaging maps to the habit the product creates |
| Sources | Tier 1: primary WTP evidence. Tier 2: competitor pricing pages; SaaS pricing benchmarks. Tier 3: pricing blogs. Excluded: pricing advice with no stated segment |
| Collection | DUAL. Legs: status (official), depth (all). Differ by: source_class. Restrict to named domains: yes |
| Merge | adversarial. Blind two-pass: never. Merge audit: no. Human review: the user |
| Verification | competitor prices, dated |
| Deliverable | Two pricing options with anchor rationale and a test plan. Format: short table. Confidence tiers: yes. Claim ledger: no |
| Quality gates | Primary WTP evidence present; competitor prices alone do not pass; Test plan names the metric and the stop condition |
| Decision artifact | Pricing test; decision-log entry |
| Decay | 1 to 3 months. Revisit when: competitor pricing change or test result |
| Before / after / constrained by | competitive-intelligence; primary-user-research; economic-analysis / outcome-retrospective / none |
| Anti-patterns | Pricing from competitors only |

### process-methodology-research

**Process and Methodology Research.** Also called: framework research; how practitioners do X; method selection; VE; DMAIC; Diátaxis.

| Field | Value |
|---|---|
| Decision it feeds | Which method to adopt or adapt, and whether the familiar one actually fits |
| Effort | M |
| Triggers | best framework for; how do practitioners; methodology for; is there a better way to structure / request is about a way of working; not a technology |
| Required inputs | the problem; the current process; constraints |
| Optional inputs | methods already in use; team size |
| Key questions | Which methods address this problem, and where did each originate; What does each hide or assume; What do practitioners change when they apply it; Does the familiar method fit, or is it just familiar |
| Sources | Tier 1: originating texts and standards. Tier 2: practitioner case accounts. Tier 3: summaries; courses. Excluded: second-hand summaries as sole basis |
| Collection | DUAL. Legs: depth (official), breadth (practitioner). Differ by: source_class. Restrict to named domains: no |
| Merge | depth_first. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | attribution of each method to its origin |
| Deliverable | Method comparison with fit assessment and adaptation notes. Format: table plus short narrative. Confidence tiers: yes. Claim ledger: no |
| Quality gates | Fit tested against the stated problem, not assumed from familiarity; Each method's origin named; What each method hides is stated |
| Decision artifact | Adopted method spec, often a skill |
| Decay | 12 months or more. Revisit when: the method fails in use |
| Before / after / constrained by | none / strategic-novel / none |
| Anti-patterns | Framework chosen because it is familiar; Building a skill before the method is tested by hand |

### strategic-novel

**Strategic and Novel Research.** Also called: gap in the literature; first-principles research; cross-domain synthesis; Research 2E.

| Field | Value |
|---|---|
| Decision it feeds | A reasoning methodology or knowledge base for an agent, or a capability no existing source describes |
| Effort | L |
| Triggers | this is a gap in existing literature; reason from first principles; novel research / the target audience is an agent; downstream use is a reasoning spec |
| Required inputs | research objective; target audience; downstream use; what existing literature covers |
| Optional inputs | adjacent domains to draw from |
| Key questions | What does adjacent literature say that transfers; What can be inferred from first principles where evidence is thin; What taxonomy organizes the space; What would need to be true for the synthesis to be wrong |
| Sources | Tier 1: primary case studies; post-mortems. Tier 2: adjacent-domain literature. Tier 3: first-principles reasoning; clearly labeled. Excluded: none |
| Collection | FULL. Legs: depth (all), breadth (analyst), recency (practitioner). Differ by: approach. Restrict to named domains: no |
| Merge | adversarial. Blind two-pass: when_reversal_cost_high. Merge audit: yes. Human review: the user |
| Verification | every case study cited |
| Deliverable | Taxonomy, reasoning framework, case list, each claim tagged evidence or inference. Format: structured document; KB entry. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Every claim tagged evidence or inference; no unlabeled inference; Falsification conditions listed; Taxonomy tested against at least three real cases |
| Decision artifact | Agent reasoning spec or knowledge-base entry |
| Decay | 12 months. Revisit when: a real case contradicts the framework |
| Before / after / constrained by | process-methodology-research / disconfirmation / none |
| Anti-patterns | Inference presented as finding; Framework never tested against a case |

### tool-fact-audit

**Tool and Model Fact Audit.** Also called: freshness audit; model release audit; is X stale.

| Field | Value |
|---|---|
| Decision it feeds | Whether the pinned facts in the user's skills are still true |
| Effort | S |
| Triggers | freshness check; is this brief stale; new model; did anything change / monthly cadence; vendor release announcement; a brief names a model missing from the pinned table |
| Required inputs | pinned claim table (model-facts.md; watchlist.yaml; tool-operating-profiles.md) |
| Optional inputs | vendor changelog URLs |
| Key questions | {'For each pinned claim': 'still true, changed, or unverifiable'}; What changed materially and what only cosmetically; What downstream files inherit the change |
| Sources | Tier 1: vendor official docs and release notes only. Tier 2: none. Tier 3: none. Excluded: press; forums; model self-report |
| Collection | AUDIT. Legs: verifier (official). Differ by: none. Restrict to named domains: no |
| Merge | per_claim_verdict. Blind two-pass: never. Merge audit: no. Human review: the user (approves change proposal) |
| Verification | every claim; no claim re-stamped without a fetched official source |
| Deliverable | Change proposal with per-claim verdicts, exact diffs, propagation checklist. Format: diff plus checklist. Confidence tiers: no. Claim ledger: yes |
| Quality gates | Evidence or abstain on every claim; Propagation checklist lists every dependent file; Applied bundle saved to ~/dev/skills/library, not only to the session |
| Decision artifact | Skill update, applied on approval |
| Decay | monthly, plus per release. Revisit when: vendor ships a model or changes a plan tier |
| Before / after / constrained by | best-practices-pitfalls / domain-finding-refresh / none |
| Anti-patterns | Re-stamping a claim as verified from memory; Losing the applied bundle (happened 2026-09-03) |

### domain-finding-refresh

**Domain Finding Refresh.** Also called: is this brief still valid; revisit; claim ledger refresh.

| Field | Value |
|---|---|
| Decision it feeds | Whether a past finding can be reused or must be re-run |
| Effort | S |
| Triggers | is this still true; can I reuse the X brief / revisit_date in a decision log has passed; a brief older than its half-life is about to be cited |
| Required inputs | claim ledger from the prior brief with stale_by dates |
| Optional inputs | vendor announcements since the brief |
| Key questions | Which claims are past stale_by; Which of those changed; Does any change flip the decision the brief fed |
| Sources | Tier 1: same tier_1 as the original job type. Tier 2: none. Tier 3: none. Excluded: the original brief as evidence for itself |
| Collection | AUDIT. Legs: verifier (official). Differ by: none. Restrict to named domains: no |
| Merge | per_claim_verdict. Blind two-pass: never. Merge audit: no. Human review: none |
| Verification | only claims past stale_by or with a trigger; not the whole brief |
| Deliverable | Delta report: unchanged, changed, decision impact. Format: table. Confidence tiers: yes. Claim ledger: yes |
| Quality gates | Scoped to stale or triggered claims only; Decision impact stated for every changed claim |
| Decision artifact | Updated ADR, or a "still valid as of <date>" stamp on the original |
| Decay | inherits from the original job type. Revisit when: revisit_date |
| Before / after / constrained by | any job with a claim ledger / outcome-retrospective / none |
| Anti-patterns | Re-running the whole brief when three claims are stale |

### disconfirmation

**Disconfirmation (Kill the Thesis).** Also called: premortem research; what would make this wrong; red-team the plan.

| Field | Value |
|---|---|
| Decision it feeds | Whether to stop, before an irreversible commitment |
| Effort | S |
| Triggers | what would make this wrong; kill this idea; premortem / a decision is about to become expensive to reverse; a comparative-evaluation produced a unanimous result on a contested topic |
| Required inputs | stated hypothesis or decision; what is at stake; the evidence it rests on |
| Optional inputs | prior brief's claim ledger |
| Key questions | What would need to be true for this to fail; Which of those is most likely, and what does failure cost; What is the cheapest test for each kill path |
| Sources | Tier 1: post-mortems of comparable decisions. Tier 2: practitioner accounts of the failure mode. Tier 3: base-rate literature for the reference class. Excluded: sources that support the thesis |
| Collection | HYPOTHESIS_FIRST. Legs: depth (all). Differ by: none. Restrict to named domains: no |
| Merge | premortem. Blind two-pass: never. Merge audit: no. Human review: the user |
| Verification | base rate for the reference class, if published |
| Deliverable | Kill-path list ranked by likelihood times cost, with the cheapest test per path. Format: table. Confidence tiers: yes. Claim ledger: no |
| Quality gates | At least one plausible kill path found; "none found" is a failed run, re-scope; Every kill path has a test and a cost; Reference class named |
| Decision artifact | Go or no-go with kill criteria written into the decision log |
| Decay | per decision. Revisit when: any kill criterion is met |
| Before / after / constrained by | comparative-evaluation; competitive-intelligence; primary-user-research; strategic-novel / outcome-retrospective / none |
| Anti-patterns | Run after the commitment; Sources that support the thesis allowed in |

### outcome-retrospective

**Outcome Retrospective.** Also called: calibration review; did the research work; prediction scoring.

| Field | Value |
|---|---|
| Decision it feeds | Whether this research process improves decisions, and which parts of it to change |
| Effort | S |
| Triggers | how did our past research hold up; calibration / quarterly; a revisit_date passes |
| Required inputs | decision log entries (decision; prediction; revisit_date); what actually happened |
| Optional inputs | the original brief and claim ledger |
| Key questions | Which predictions held, which failed; Did FULL beat DUAL beat SINGLE on the decisions where it was used; Which merge modes produced the findings that held; Which job types are over-run or under-run relative to their decision value |
| Sources | Tier 1: decision log; observed outcomes. Tier 2: none. Tier 3: none. Excluded: post-hoc rewording of the original prediction |
| Collection | PRIMARY. Legs: interviewer (human), depth (all). Differ by: none. Restrict to named domains: no |
| Merge | none. Blind two-pass: never. Merge audit: no. Human review: the user |
| Verification | none |
| Deliverable | Calibration table (predicted vs actual, by job type, mode, and merge mode) and a process delta. Format: table. Confidence tiers: no. Claim ledger: no |
| Quality gates | Every prediction scored; none skipped; Predictions scored as written, not as remembered; At least one process change proposed or "no change" stated with reason |
| Decision artifact | Change to the job-type records in this file |
| Decay | quarterly. Revisit when: quarter end |
| Before / after / constrained by | all / none / none |
| Anti-patterns | Scoring reworded predictions; Running the pipeline for months with no outcome data (current state) |

---

Source: Research Job Type Ontology v1.0 (September 2026). Taxonomy and record schema kept as written. Changed for this skill on 2026-12-05: legs name roles and source classes instead of apps; site restriction moved into the prompt as source tiers; storage moved to the project's research/ folder; skill pointers and owner-specific notes removed.
