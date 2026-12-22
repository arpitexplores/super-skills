# Reviewing an engineering change

Use the relevant section for a consequential change or disputed result. A private rename may need only a caller check, the diff and the usual focused tests. Keep approved project checks in force.

## React and Next.js performance checks

Apply only when the project uses the relevant framework. Verify the installed version, router, rendering mode and host limits. Trace one slow journey from navigation to useful content, interaction and durable completion. Compare the same data and conditions cold and warm. Check request order, client bytes, execution and repeated renders before choosing a change.

- Start independent reads together after their access checks. Keep dependent work ordered. For example, verify team membership before loading private totals. A slow optional chart can have its own loading and failure boundary while the order list stays usable. Check the framework actually supports the selected loading mechanism.
- Distinguish reuse within a request from a shared cache. Cache public data separately. For private results verify authorisation at read time, identity and scope, invalidation and expiry, or leave them uncached. Try two users on the same URL, repeated navigation and revoked access. Check both initial HTML and later responses.
- Split a costly optional component only if the loading and interaction measurements justify it. Avoid moving the delay to the first click. Check keyboard use, stale responses and error recovery after the change.
- A deferred callback may suit expendable diagnostics. For a critical write persist the operation or durable work item before confirming acceptance. Show completion only when verified. Test interruption and retry without a duplicate effect.

Check current [React boundaries](https://react.dev/reference/react/Suspense), [Next.js data fetching](https://nextjs.org/docs/app/getting-started/fetching-data) and [deferred execution](https://nextjs.org/docs/app/api-reference/functions/after) when relevant.

## Decide whether to refactor

Identify the actual cost of the technical debt. Look for repeated defects, changes that must stay in step, slow delivery, unsupported components or operational risk. A rarely changed component can still carry a serious risk. Explain what improves for the next change and what becomes harder to maintain. Compare with doing nothing or fixing the affected boundary. Agree a reason to revisit deferred work.

Trace consumers beyond imports when a name or format can escape the process. Check configuration, generated clients, scheduled and stored work, caches, replay sources and compatible rollback builds. Establish examples of observable behaviour before refactoring. If two totals round at different stages, calculate a case where the results differ. Check the approved rules before combining them. Record any intended correction separately.

For incompatible changes, plan how old and new versions coexist. For example, a worker may read a handler name saved days earlier. Keep the stored identifier stable if possible. Otherwise teach readers both formats before switching writers. Verify mixed versions and recovery. Retire the old format only when old writes, delayed work and replay are accounted for, including what a restore can reintroduce.

## Diagnose a fault

Separate the observed symptom from the proposed cause. Pick the smallest observation that distinguishes plausible causes. For a duplicate export row, compare stable record IDs at the page boundary and in the output. Two different records can have identical displayed values. Dropping duplicate text could hide the fault and lose valid data.

Keep the original failure. Compare the same input, revision and conditions while varying the suspected factor, such as ordering, time, concurrency or shared state. For a live incident prioritise authorised containment. If direct reproduction would repeat a harmful effect, use existing evidence, an isolated replay or an independent invariant. State what the evidence supports and what would change the conclusion. A simulated failure cannot establish a live cause on its own.

## Design scenarios from actual use

1. Start with the decision and what the request permits. A plan gives cases. For authorised testing, check prerequisites and run the available safe tests. Confirm the correct build, accounts and isolated stores before writes. Do not repair during verification alone.
2. Trace both directions. Match promised outcomes and support reports to entry points, state transitions, shared components, storage, background triggers and external services. Look for paths missing from the documentation and promises with no working path. Keep conflicting rules open while testing independent behaviour.
3. For each critical rule name the actor, starting state, trigger, expected visible and durable outcome, later effects, and what must never happen. Get the expectation from a requirement, approved example or independent rule. A test that copies the implementation may repeat its error.
4. Select cases by failure mechanism. Explicitly include rare high-impact combinations. Sample ordinary variations that exercise equivalent behaviour. Give exploratory testing a question and stopping point. Preserve a short reproducer for discoveries.

| What might fail | Cases worth trying | Evidence to inspect |
| --- | --- | --- |
| Limit, eligibility or permission | Either side of a boundary, exact limit, revoked role during the task | Allowed result, useful refusal and absence of forbidden effects |
| State or order | First, repeat, cancelled, interrupted and resumed action, later event arriving first | One valid transition, stored history and another user's view |
| Shared capacity | Overlap two actors, reverse their order, retry after a lost reply | Capacity invariant, each actor's outcome and downstream effects |
| Service handoff | Valid response, delay, malformed reply, partial completion and redelivery | Contract, persistent work, reconciliation and actual recipient outcome |
| Shared interface | Empty and crowded states, alternate input, resizing or upgrade mid-task | Content, focus, saved work and recovery across consumers |

Choose the cheapest check that can expose each fault. Combine focused logic tests with contracts and real integration boundaries where warranted. Trace a critical journey end to end. Skip irrelevant layers. Mark what a substitute cannot prove. When scale matters, add realistic peak, sustained and recovery conditions within agreed limits.

## Change protection

- Define the smallest intended difference and the behaviours to preserve. Include shared configuration, generated assets, saved data, flags, cached clients, delayed jobs and other roles where affected. Check the actual starting revision and pending work. Reuse current evidence, otherwise take a focused baseline when safe. Do not revert someone else's work to manufacture a baseline.
- Pair the failing example with a valid neighbouring case. If repeat enrolment in the same class is forbidden, also try the same person in a different class. Check the right confirmation and stored effects for both. Where replay is unsafe, use an isolated substitute or trace and disclose the gap.
- Compare equivalent conditions. Distinguish a pre-existing failure, new failure, intermittent result, missing test and changed requirement. Inspect assertions and skips. For a material rule try a known bad result in an isolated fixture. Preserve the original visual reference, review intentional changes against an independent expectation and compare again without update mode.
- Recheck the cumulative change after later fixes, merges, dependency updates or configuration changes. Refresh affected earlier passes on the exact final build. If two changes pass alone but fail together, investigate the combination. Record the requested outcome and protected outcomes separately. Withhold only conclusions that lack evidence. For a narrow change keep this to a focused check.

## Choose and verify tests

- Start with the smallest credible set covering the changed contract, its consumers and consequences. Expand for shared configuration, generated artefacts, schema changes, uncertain dependencies or conflicting results. Follow actual project requirements for broader checks.
- For test selection changes, validate the selection against wider runs on matched revisions, including past regressions. Compare failures missed and their severity, time to first useful failure, time to merge and total runner use. A faster parallel run can cost more. If the mapping is incomplete, retain wider checks for the affected scope.
- Check what the runner collected, skipped and executed. Confirm that the intended assertions ran against the right build. For a critical rule, try a known bad input or prior implementation and a valid alternative. Investigate a test that accepts both or rejects a valid alternative. Review changed expectations against independent requirements, including snapshots and mocks.

## Compare AI-assisted work

When deciding whether a coding approach improves delivery, compare equivalent tasks from the same starting state with the same acceptance rules. Separate first-attempt success, success within a matched budget and consistency across repeated runs. Count failures, discarded attempts, review and repairs through acceptance. Report elapsed time, human effort and direct cost separately unless a valuation is agreed. If only the winning patches remain, limit claims accordingly. Independent model evaluation belongs to 4.8.

Use existing records when authorised. Preserve the decision, verification evidence, exceptions and remaining risk. A user can accept a trade-off without turning an untested claim into a pass.
