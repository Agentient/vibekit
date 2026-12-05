---
name: "architecture-discovery"
description: "Use when the user says \"discover\" or \"discovery first\", or starts a new architecture or design: builds the question set, assumption log and stakeholder plan before any design."
---

# Architecture discovery

Purpose: stop design from resting on unasked questions. No diagram, component list or target state until the readiness gate passes, unless the user says "skip discovery".

## Step 1. Frame (ask, one question at a time)
1. What decision will this architecture support, and who makes it?
2. Who is the audience for the result (execs, peers, engineers)?
3. When is it needed?
If the user already said these, restate them in one line each and move on.

## Step 2. Gather what already exists
Before asking anything else, read what is in reach: memory files, project files, prior docs, the competence map if one exists for this area. List what you found in 3 to 5 lines. Never ask the user for something a source already answers.

## Step 3. Build the question set
Write 3 to 5 questions per category, specific to this system. Skip a category only with a one-line reason.
- Outcome: what changes for the business, and how it is measured
- Users and volume: who uses it, how many, peak load, growth
- Current state: what runs today, who owns it, what is painful
- Data: sources, classification, quality, residency, retention
- Integration: upstream and downstream systems, contracts, ownership
- Non-functional: latency, availability, offline needs, recovery targets, as numbers
- Security and compliance: identity, data protection, threats, regulations
- Operations: who runs it, monitoring, incident path, cost owner
- Constraints: budget, standards, vendor commitments, deadlines
- Adoption: who must change how they work, and what training it needs
For enterprise or platform work, add: global scale, latency and offline behavior at the edge (stores, branches, devices), change management, brand and privacy risk, decision rights and platform ownership.

Tag each question with who answers it. Use the competence map's Own / Co-own / Specialist split when it exists. Mark the 5 questions whose answers would change the design most.

## Step 4. Assumption log
List every assumption the design would otherwise rest on, as a table:
| Assumption | Why we believe it | Risk if wrong (High/Med/Low) | Who confirms | By when | Status |
Include assumptions the user did not state but the question set exposes. Never fill an answer with a guess presented as fact.

## Step 5. Stakeholder plan
For each person or role: their top 3 to 5 questions, in order, and a one-line reason they matter. Start with current-state walkthroughs with system owners.

## Step 6. Readiness gate
Design may start when:
- Every High-risk assumption has a named confirmer and a date
- At least one current-state walkthrough is done for each system the design touches
- Non-functional targets exist as numbers, not adjectives
- The 5 highest-impact questions are answered or explicitly parked with a reason
Report the gate as pass or not yet, with what is missing.

## Output
One discovery pack, short enough to scan in 2 minutes:
1. Frame (3 lines)
2. What we already know (sources named)
3. Top 5 questions, with owners
4. Assumption log
5. Stakeholder plan
6. Readiness gate status
Offer to save it as a doc. Then ask the user to answer the questions they can answer themselves, one at a time.

## Re-running
When the user comes back with answers, update the assumption log statuses, re-check the gate, and list only what changed.

## Style
Plain 10th-grade English, short sentences, no em dashes. Questions must be specific to this system, never generic checklist filler.