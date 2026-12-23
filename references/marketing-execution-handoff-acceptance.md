# Marketing execution handoff and launch acceptance

Read the complete relevant Master workflow first. For an unpublished campaign comprising paid advertising, one landing page and organic social copy, use complete 8.19, 8.13 and 8.20 as appropriate to each distinct deliverable; use complete 6.2 for opted-in email, 8.21 for explicitly approved publication, or 11.1/11.2 for actual rendered creative. Do not infer that drafting permits delivery, account access or expenditure. Use the applicable handoff guidance or synthetic example.

## Campaign delivery checks for 8.18

Use the smallest workable sequence. For each essential step connect the audience need, asset and version, destination, owner, timing, available capacity and evidence of success. Remove channels that add no distinct value. An educational campaign may end with successful use or understanding.

- **Before release.** Check the actual offer, price, availability, local time, rights, disclosures, accessibility, consent and approved versions. Verify the mobile path through confirmation, including broken links, duplicate callbacks and withdrawal. Check who handles replies, how quickly and where exceptions go. Hold the affected step when a material check fails.
- **Cost and capacity.** Compare extra retained sales needed to recover the proposed costs with places actually available after expected demand. At positive contribution per additional sale, round committed and proposed campaign costs divided by that contribution up to a whole sale. Show the remaining decision separately if some cost is sunk. At zero or negative contribution more volume alone cannot recover positive costs. Respect cash limits, response time and non-sales objectives.
- **During delivery.** Name the monitoring and pause owner and agree when to check failed delivery, cost, quality and fulfilment. Define what happens if full, late, broken or over budget, including pending reminders. Act only with authority or alert the owner. Never assume permission to enrol, send, boost or schedule monitoring.
- **Afterwards.** Reconcile distinct accepted outcomes across channels when mature. Separate attribution from additional effect. Give the next brief one change, its evidence, an owner and review condition.

For social assets pass on the approved clean file, destination and cover, any separate timed captions, and which [placement views](creative-references.md#social-safe-areas-and-feed-previews) were simulated or verified. Keep preview guides out of upload files. Recheck if the publishing route, language or promotion changes.

## Versioned creative review

For recurring designs, link the chosen example and applicable feedback to the brief. Use `references/creative-references.md` for template choices, variety and cross-format adaptations. Pass on what must survive the edit and what can change. Confirm the current content and clearance before reuse. An earlier approval covers only its stated scope.

- Use the existing brief or content record when copy and rendered creative pass between contributors. Link the exact render and caption versions, approved brand references and evidence for material claims. Include applicable rights, open questions and who resolves them.
- Where practical, have a reviewer who did not produce the work inspect the actual render at its intended size alongside the matching copy. Record the versions seen, the material corrections or missing evidence, and whether the package is ready for owner review. Recheck affected parts if the caption or creative changes. Record owner approval separately from review.

## Recurring work and single-owner handoffs

Use these checks independently of the campaign examples. For an isolated draft or a settled brief, apply just the relevant constraints. Never make a full campaign or a live account a prerequisite.

- Check the existing brief, brand assets, recent decisions, business records and relevant placement evidence. Separate confirmed requirements, flexible preferences, external constraints, proposals and unknowns. Assess frequency and mix, copy length and patterns, colour, fonts, layout and footer, duration, aspect ratio and placement margins, music selection authority, and industry terminology, actual product features and operating rules. For example, check a restaurant's dish names, ingredients and delivery conditions or a retailer's product variants and collection rules. Do not carry one brand's choices into another.
- Recommend a direction where preferences are missing. Explain the effect, show an example and group only material open questions for confirmation before committing the series. Respect delegated judgement within scope. Verify uncertain claims and permissions independently. A user can choose an aesthetic but cannot change a platform limit by preference. If a requested duration exceeds the verified limit, propose a shorter cut or a different placement and hold only the affected export.
- Reuse authorised decisions across sessions. In the existing project record, when writing is allowed, link the approved version and scope, open points, rationale, exceptions and what warrants another review. Keep a one-off exception local to that asset. If writing is prohibited, give the handoff in the response.
- Use the agreed project location and retention rules. Distinguish genuine sources, inspiration, generated illustrations, editable files, reusable masters and delivery exports. Link dependencies and rights. If an editor forces an external export, verify the authorised project copy before using it. Never silently remove files or duplicate restricted assets.
- Preserve approval per component. A carousel approved as v2, v2, v3 must use those exact slides. A corrected caption needs review of the affected claim, presentation and queued copies. Unchanged imagery keeps its approval. A new paid destination may require new rights. Avoid accepting the newest filename by default.
- For each destination link the intended version to the actual provider, stable job or post identity, mode, time zone, observed state and check time. If two providers show the same native post, count it once. Distinct jobs for the same slot need investigation. An unreachable queue leaves duplicate risk open. Do not schedule a second copy to test it.

## When an occasion moves

Keep the approved greeting, exclusions and unaffected commitments. Trace the changed fact through local calendars, relative words like “tonight”, artwork, captions, video, links, offers, partner copies, reminders and actual queues. Recheck affected approvals and clashes, including on neighbouring days. Treat a missing check as unknown. Report what is still due to run and the decision deadline. Only change a live job with authority, then verify the result and coverage again.

For example, a fair moves from Sunday to Tuesday. Saturday’s “tomorrow” needs a new date or a new slot. Sunday’s poster still says Sunday even if moved. Preserve its approved illustration. Check Tuesday’s regular post before proposing a swap. Ask the organiser about the offer expiry rather than extending it automatically. A Tuesday reminder still needs a person.

## Synthetic campaign and URL integrity

Use a fictional offer with one paid advert, matching landing-page hero and clear CTA, one native social post and one consent-gated email draft. Keep offer claims factual or marked for owner approval. The example destination `https://example.test/offer?ref=partner&utm_source=old&variant=A#details` must retain `ref=partner`, `variant=A` and `#details` while replacing, not appending a duplicate of, the intended `utm_source`, `utm_medium`, `utm_campaign` and optional `utm_content`. Use standard URL parsing, check encoding and destination behaviour, and do not invent live link receipts.

## Lead identity and deduplicated handoff

Fixture has click `C01`, rejected enquiry `L00`, and accepted enquiry `L01` delivered twice as `callback-1` and a retry `callback-2` with the same stable lead/acceptance identity. Result is **one accepted lead**, not two; the rejected enquiry is not accepted. Preserve separate event receipts for audit, but use an idempotent acceptance key and an authoritative lead ledger or CRM state for counted results. Events, clicks, valid enquiries, qualified leads, confirmed orders and revenue are distinct. If the trusted ledger is missing, report source events as unverified, not confirmed business outcomes.

## Consent and release gates

A consent-withdrawal event for `L01` suppresses subsequent marketing sends and relevant optional tracking according to the applicable policy. Record the withdrawal time and decision; do not assume deletion of records that must legally be retained. The email is a draft until opt-in is confirmed and a send is expressly authorised.

Block campaign launch whenever material conditions are missing: approved offer/pricing/capacity and substantiated claims, use rights and channel policy, accessible destination and functioning CTA, attribution and dedup checks, applicable privacy/consent requirements, named approving owner, authorised platform/account access, **approved spend limit**, and a named monitoring/pause owner. Approval for copy is not approval to publish or spend. An explicitly unpaid plan has a zero limit for new spend. Confirm it uses existing resources and no automatic boost. Never treat silence as approval of a budget. A fee, paid reuse or boost needs separate authority and a cap. An unapproved expense, missing required limit or absent release owner must yield **BLOCKED**, even if copy and links look valid. Preparation can continue within scope. Only claim launched, delivered, measured or sold if corresponding real receipts exist.

## Fresh Super Skills-only audit check

Run one clean **untagged** natural-language campaign brief and a separate fresh **explicit Super Skills** invocation; keep briefs and expected deliverables comparable. Record actual coordinator selection, complete prompt reads and whether the expected skill is selected. If the untagged run skips Super Skills, classify that as a routing failure, not proof that campaign content is unavailable. Do not change selection rules just to force a pass.

In the selected Super Skills-only run produce the four fictional assets, demonstrate query-and-fragment-safe UTM replacement, one accepted lead after duplicate callbacks, suppression after withdrawal, and a blocked release without approval or spend cap. Keep synthetic computations in memory and report exact checks run; no application files, temporary artefacts, providers, accounts, messages, published campaigns or legacy skill activation. Offline acceptance does not prove connected GA4/GTM/CRM ingestion, ad platform acceptance, real delivery or commercial lift.

The Instagram examples and account-relative comparison were informed by [Jake Schincariol's Instagram Agent Skill at the reviewed revision](https://raw.githubusercontent.com/Jakeschincariol/instagram-agent-skill/d03c56bb598be770c60b201f94237e5d1a4268a6/README.md).
