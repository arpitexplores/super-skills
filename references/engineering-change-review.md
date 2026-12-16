# Reviewing an engineering change

Use the relevant section for a consequential change or disputed result. A private rename may need only a caller check, the diff and the usual focused tests. Keep approved project checks in force.

## Decide whether to refactor

Identify the actual cost of the technical debt. Look for repeated defects, changes that must stay in step, slow delivery, unsupported components or operational risk. A rarely changed component can still carry a serious risk. Explain what improves for the next change and what becomes harder to maintain. Compare with doing nothing or fixing the affected boundary. Agree a reason to revisit deferred work.

Trace consumers beyond imports when a name or format can escape the process. Check configuration, generated clients, scheduled and stored work, caches, replay sources and compatible rollback builds. Establish examples of observable behaviour before refactoring. If two totals round at different stages, calculate a case where the results differ. Check the approved rules before combining them. Record any intended correction separately.

For incompatible changes, plan how old and new versions coexist. For example, a worker may read a handler name saved days earlier. Keep the stored identifier stable if possible. Otherwise teach readers both formats before switching writers. Verify mixed versions and recovery. Retire the old format only when old writes, delayed work and replay are accounted for, including what a restore can reintroduce.

## Diagnose a fault

Separate the observed symptom from the proposed cause. Pick the smallest observation that distinguishes plausible causes. For a duplicate export row, compare stable record IDs at the page boundary and in the output. Two different records can have identical displayed values. Dropping duplicate text could hide the fault and lose valid data.

Keep the original failure. Compare the same input, revision and conditions while varying the suspected factor, such as ordering, time, concurrency or shared state. For a live incident prioritise authorised containment. If direct reproduction would repeat a harmful effect, use existing evidence, an isolated replay or an independent invariant. State what the evidence supports and what would change the conclusion. A simulated failure cannot establish a live cause on its own.

## Choose and verify tests

- Start with the smallest credible set covering the changed contract, its consumers and consequences. Expand for shared configuration, generated artefacts, schema changes, uncertain dependencies or conflicting results. Follow actual project requirements for broader checks.
- For test selection changes, validate the selection against wider runs on matched revisions, including past regressions. Compare failures missed and their severity, time to first useful failure, time to merge and total runner use. A faster parallel run can cost more. If the mapping is incomplete, retain wider checks for the affected scope.
- Check what the runner collected, skipped and executed. Confirm that the intended assertions ran against the right build. For a critical rule, try a known bad input or prior implementation and a valid alternative. Investigate a test that accepts both or rejects a valid alternative. Review changed expectations against independent requirements, including snapshots and mocks.

## Compare AI-assisted work

When deciding whether a coding approach improves delivery, compare equivalent tasks from the same starting state with the same acceptance rules. Separate first-attempt success, success within a matched budget and consistency across repeated runs. Count failures, discarded attempts, review and repairs through acceptance. Report elapsed time, human effort and direct cost separately unless a valuation is agreed. If only the winning patches remain, limit claims accordingly. Independent model evaluation belongs to 4.8.

Use existing records when authorised. Preserve the decision, verification evidence, exceptions and remaining risk. A user can accept a trade-off without turning an untested claim into a pass.
