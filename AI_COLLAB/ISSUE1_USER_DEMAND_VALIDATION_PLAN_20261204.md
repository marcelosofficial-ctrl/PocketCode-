# Issue #1 — user-demand validation plan

**Date:** 2026-12-04  
**Status:** Protocol prepared; NOT AUTHORIZED for recruitment, outreach, recording or sessions. No user validation has occurred.  
**Scope:** Test the problem/workflow hypothesis only. This does not authorize a prototype, host, runtime, provider, account or spend.

## 1. Objective and hypotheses

Determine whether a narrow group of AI-assisted script users repeatedly loses time or confidence moving between generated code, an available runner, real results, an AI assistant and a corrected attempt—and whether a portable evidence/receipt workflow improves this over their existing tools.

**H1:** People who use AI to create/modify small scripts and sometimes work without a PC experience recurring friction verifying execution and transferring trustworthy evidence into a correction cycle.

**H0:** Existing runners/editors/terminals and copy/paste are adequate; provenance/recovery is not a recurring problem; or a receipt adds more effort than it removes.

Secondary hypotheses: file transformation is more valuable than console-only output; explicit copy/paste is acceptable; recovering a completed result after publication failure matters; users value the distinction between host-observed evidence and generated/simulated text.

Do not pitch PocketCode as built or claim competitors lack these capabilities.

## 2. Target segment and sample

**Initial segment hypothesis:** people who used an AI assistant to create or modify a small Python script in the last 30 days and attempted to run, inspect or debug it on a phone/tablet or while away from a PC.

Screen for recent behavior, not job title or enthusiasm. Beginners and experienced users may both qualify; record experience separately. Do not combine materially different segments into one result.

Aim for **6–8 exploratory sessions**, with **at least 5 completed sessions in one coherent segment** before making a directional assessment. This is not a representative or statistically powered sample. If fewer than five qualify, report INCONCLUSIVE; do not weaken the screen to fill a quota. Recruitment channels, compensation and participant contact require separate owner approval.

## 3. Screening, consent and privacy

Screen with:
1. Have you used an AI assistant to write/change Python in the last 30 days?
2. Did you try to run or debug it? On what device and with which tool?
3. Have you done this when a PC was unavailable or inconvenient?
4. Can you describe the most recent occasion without sharing private code/files?

Include a concrete recent example; exclude purely hypothetical interest. Before any session, explain purpose, voluntary participation, duration, notes/recording, access and retention/deletion. Obtain explicit participation consent and separate recording consent; default to no recording. Never request passwords, API keys, private repositories, customer data or personal files. Use synthetic fixtures. Allow skipping/stopping. Keep notes pseudonymous and never commit identifiable participant data to this public repository.

## 4. Session sequence (30–40 minutes)

### A. Recent-behavior interview (8–10 min)

Before mentioning PocketCode or receipts, ask:
- "Tell me about the last time an AI gave you code you wanted to run."
- "What did you do next? Walk me through the actual steps."
- "Where did it get difficult, slow, confusing or fail?"
- "How did you decide whether it worked?"
- "How did you get the result/error back to the AI? What was missing?"
- "Did you retry? What happened to the earlier result?"
- "How often has this happened recently? What did it cost you?"
- "What did you use instead when it did not work?"

Probe for recency, frequency, workaround and consequence. Ask for observable actions, not agreement with a problem statement. Separate unaided recall from artifacts voluntarily shown.

### B. Baseline task (8–12 min)

Offer a harmless synthetic CSV task: run a short Python script that normalizes a text field, counts rows/categories and writes an output file. Let the participant use their existing preferred tools/device. Ask them to inspect the actual result and explain how they would send a failure/result to their AI. No install, account, payment or private data is required. They may stop or decline.

Observe the actual tool/device; steps and context switches; source/input/output identity; success/failure determination; evidence transferred to the AI; output retrieval/integrity; whether results can be recovered without rerunning; help required. Measure elapsed time only with a consistent stopwatch protocol and label it a session observation. Do not run arbitrary participant code. If their usual tool is unavailable, mark baseline BLOCKED rather than silently substituting another environment.

### C. Concept walkthrough (8–10 min)

Show a static **concept-only** sequence, not a live product:
1. explicit source/input import;
2. task and distinct attempt identity;
3. receipt containing only host-observed facts, with unknowns explicit;
4. output artifact inventory/integrity;
5. explicit copy/export to the user's chosen AI;
6. proposed correction/diff requiring approval;
7. new linked attempt preserving prior evidence;
8. retrieve the same completed result if publication fails, without rerunning code.

Ask the participant to explain what happened, what the receipt proves/does not prove, what they would do next, and what seems unnecessary or missing. Ask which existing step this replaces and which extra steps it adds. Never imply the concept executed code or produced a real result.

### D. Choice probes (4–6 min)

Ask: "What would you use for your next real task—your current process or this concept? Why?" "What would need to be true before you trusted it?" "What would make you stop?" "When did you last choose or pay for a tool for this exact problem?" Ask whether follow-up contact is welcome, but do not contact without approval.

Do not use compliments or "Would you use this?" as primary evidence. Recent behavior, workarounds and actual commitments outweigh stated enthusiasm.

## 5. Evidence capture and classification

For each pseudonymous participant record eligibility, experience band, recent-task recency, device/tools, baseline completion/block reason, observed steps, context switches, help, measured time (if any), handoff behavior, artifact retrieval, concept comprehension, choice and unknowns. Record quotes only with consent.

Classify each finding:
- **OBSERVED:** directly seen during session.
- **PARTICIPANT-REPORTED:** memory, frequency, pain, workaround or preference.
- **ARTIFACT-VERIFIED:** non-sensitive evidence voluntarily shown and inspected with permission.
- **CONCEPT-REACTION:** response to static walkthrough, not usage.
- **INFERRED:** researcher interpretation, separate from observations.
- **UNKNOWN / NOT OBSERVED:** unavailable, unasked or unverified.

Code problem recency, frequency, severity/consequence, workaround and confidence. Retain negative/contradictory cases. Do not turn a small participant count into a population estimate or statistical-significance claim.

## 6. Precommitted directional rules

Assess only after at least five eligible sessions in the same segment.

**Problem signal — continue discovery only if:**
- at least 3/5 independently describe a recent concrete episode of the same core friction; and
- at least 3/5 show or describe a workaround with meaningful effort, repeated context loss, uncertainty or consequence;
- the problem is present before concept exposure, not induced by leading prompts.

**Workflow signal — supports proposing a later controlled prototype, not automatic authorization, only if:**
- at least 3/5 accurately explain what the receipt proves and its limitations;
- at least 3/5 identify a specific existing step the workflow would replace or improve; and
- baseline observations show a real gap in evidence transfer, artifact retrieval or attempt continuity, without unresolved safety/trust misunderstanding.

**Weak/negative:** If 2/5 or fewer report recent concrete friction, current tools solve it with little effort, or the concept adds steps without valued outcome, do not proceed to UI investment. Reframe the segment/hypothesis; do not relabel negative findings as validation.

**INCONCLUSIVE:** fewer than five eligible sessions, mixed segments, baseline blocked, concept misunderstood or evidence inconsistent. Revise/recruit a coherent segment only after approval.

These are exploratory thresholds, not statistical proof, product-market fit or technical acceptance.

## 7. Separate gates and stop conditions

Positive demand does not satisfy Issue #1's backend, cost, finite-case, isolation/security, retention/latency/provider-limit or authorization criteria. It does not itself authorize a mobile UI prototype.

Before a later prototype proposal, separately require a real owner-approved $0 host/candidate and exact device/browser context under D-004/D-005/D-006; host-attributed execution receipt and verifiable artifact; truthful publication/recovery and explicit correction approval; appropriate security, retention, latency, failure and cost evidence; and a separately approved bounded prototype scope.

Stop if sensitive data is requested/exposed, a step needs an unapproved install/account/payment, a concept screen is mistaken for real execution, safety claims cannot be explained truthfully, or consent is absent. Record the stop reason; do not improvise around constraints.

## 8. Status and next action

**NOT AUTHORIZED / NOT RUN:** no recruitment/contact, sessions/recordings, device actions, prototype, account, installation or spend. This is a prepared protocol only.

Next: owner review/authorization of target segment, recruitment channel, consent/retention procedure and whether sessions may occur. Until then, contact nobody. Issue #1 remains OPEN with seven unchecked criteria. D-004/D-005/D-006 unchanged; preserve LOOP-01..14, CASE-01..16 and all D/OD identifiers.
