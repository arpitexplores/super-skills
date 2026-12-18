# Release and SLO gate acceptance

Use after reading the complete selected workflow for material infrastructure, backend, mixed-workload testing or release decisions (typically 9.4, 4.3 or 5.1; 9.1 owns launch decisions). Apply only relevant criteria. It is acceptance guidance, not a deployment engine, monitoring integration, automatic rollback policy or substitute for real authorised operations.

When device support affects launch, compare required journeys with current evidence for the distributed build using `references/device-and-responsive-testing.md`. Separate a missing mandatory test from an optional unsampled combination. Do not infer a physical-device or upgrade pass from emulation or a clean install.

## Build and start contract

- Identify the approved commit, lockfile and package-manager version, build command, expected generated artefact, actual runtime start command, runtime configuration and environment. Verify the artefact that the production command will run exists and is compatible with that command. Compilation, a source-level check or successful package installation alone does not prove production startup.
- Keep preview and production secrets, data destinations and public URLs distinct. Report unrun smoke checks, missing dependencies and unknown production settings as unverified, not passed.

## Environment map for deployment and handover

When staging or preview and production are in scope, record the mapping in the project's existing release or handover record. Reuse existing service and billing inventory entries. The columns below are an example. Use the actual environments and omit fields that do not apply.

| What to map | Staging or preview | Production |
| --- | --- | --- |
| Deployment | Repository, deployment branch or trigger, host and preview URL | Repository, approved branch or release tag, host and live URL |
| Data and jobs | Test database, storage, queues and job or webhook destinations | Live database, storage, queues and job or webhook destinations |
| Analytics and messaging | Analytics disabled, test property or stream, or verified test exclusion. Email and SMS sandbox, disabled sending or approved test recipients. | Intended analytics property or stream, and authorised email and SMS senders |
| Access and operations | Credential references, access restrictions and test alert destination | Credential references, responsible alert recipient and link to the billing owner |

Verify the map against accessible provider configuration and observed deployments. Confirm staging indexing protection and check that staging activity stays out of production reporting, customer messaging and live data. Use safe test fixtures for side-effect checks. Record missing access or evidence as unverified. Link the same map from the handover record and keep deployment and client acceptance decisions separate. Include credential names or secure references only.

## Launch controls and recovery

- When launch depends on a hard spending or capacity limit, verify the scope of enforcement across revisions, regions and callers, including deployment overlap, in-flight work and delayed reporting. Check the behaviour at exhaustion and on recovery in an authorised environment. Follow `references/project-budget.md` for spending controls. A warning alone cannot satisfy a hard limit. Keep unrelated launch decisions separate.

- Where deployment and activation can differ, assess readiness and approval for each separately. Distinguish the proposed revision, the running build and configuration for each service, and later commits that only record evidence. Resolve conflicts with older plans using the latest authorised decisions. Trace critical controls from the agreed setting to the code or infrastructure that enforces it. A configuration check, hidden button or healthy probe alone cannot prove the action is blocked.
- For a restricted launch or pause, check what happens if the setting is missing, reset on restart or replaced by an older value on restore. Verify that each relevant entry point refuses prohibited new work while accepted work can finish or be reconciled safely. If that boundary is unverified, hold the step that relies on it. Never toggle controls or trigger real effects during a read-only assessment.
- For required recurring safeguards such as backups, distinguish a one-off rehearsal from active coverage. Verify the schedule, a recent successful run, independent detection of missed runs and alert delivery to the responder. Keep deferred requirements open unless the approver explicitly accepts the risk.

## Monitoring evidence required for a release gate

- Bind each decision to the expected release ID, service, environment, traffic scope, metric definitions, UTC time window and freshness limit. Reject a sample from an earlier version or a stale window even if its numeric value appears healthy.
- Require present, parseable **finite numeric** measurements. Missing series, empty arrays, malformed values, `NaN`, infinity, unexpected labels, timeouts and partial telemetry cannot produce a green gate. A shell command exiting zero is not evidence the underlying metric is valid.
- Define the numerator, denominator, units, sample window and minimum traffic. For request error ratio, compute `matching_error_requests / matching_total_requests` over the same interval and label set. A counter rate in errors/second is **not** a percentage; compare rates only when both numerator and denominator rates are compatible. Do not divide by zero. A low-traffic window is **insufficient evidence**, not success.
- Validate and aggregate every relevant series for the intended release. Never inspect only the first response series while silently ignoring other instances, regions or status groups. If labels or series are missing, report coverage and block or escalate according to the approved policy.
- Define alert thresholds, duration, minimum observations, owners and an override/hold policy before promotion. A healthy readiness HTTP response alone does not establish error budgets, functional journeys, data compatibility or safe rollback. Avoid automatic rollback on an unqualified generic health check.

## Recovery and rollback contract

- Verify whether the previous application artefact can still read/write the **current** schema, credentials and external contracts. An incompatible migration or destructive data change can make rollback unsafe even when the old image starts.
- Where rollback is unsafe, block it and use an approved forward-fix, compatible restore, tested backup or other recovery plan. Name the decision owner, data-loss/risk conditions, dependencies, RTO/RPO where relevant and what approval is required.
- After an authorised recovery, verify the actual restored release/version, health, safe data state and at least one critical user journey. Report what was inspected versus what was only proposed; do not assert recovery from a plan.

### Verify the affected scope

- A partial launch needs evidence that shared scripts, jobs, destinations and restored defaults cannot activate the held capability. Reuse unaffected checks. Revisit a wording change if it promises an outcome such as completed erasure while the operation can still be pending or fail. Check the promise against the underlying result.
- For a critical outage, trace dependencies shared by the service, alerts, operator access and recovery. Check who notices an absent success and who takes over if a warning goes unanswered. With the affected channel assumed unavailable, verify an independent route and the ability to act. Distinguish a proposed fallback, a walkthrough and demonstrated recovery by the responsible operator.
- Compare elapsed recovery time and the last trustworthy restore point with agreed time and data-loss limits. Identify missing or uncertain intervals. Reconcile later cancellations, permissions, data restrictions and external effects before allowing affected reads, retries or deliveries. Check backlog age, drain capacity and outcomes. Report availability, safe resumption, remaining duties and recipient acceptance separately.
- For example, an older copy contains a scheduled delivery cancelled after the snapshot. A healthy service and a draining queue cannot prove safe dispatch. Check the cancellation against authoritative evidence, prevent stale delivery and reconcile any uncertain earlier attempt. Allow demonstrably independent work to resume within existing authority.

## Small synthetic Super Skills-only fixture

Use mock responses and in-memory data, without contacting a real provider or writing files. Choose a simulated release `release-B`, a known expected build artefact and runtime start command, an error ratio threshold of 1% and a minimum of 100 representative requests over a recent approved interval.

1. Valid `release-B` data with 2 matching errors / 500 matching requests gives 0.4% and may pass the telemetry criterion only if freshness, coverage, artefact and all other required checks pass.
2. Empty results, missing denominator, zero traffic, 20 requests below the minimum, `NaN`, infinite values and a response with one healthy series plus another unhealthy series must **not** pass.
3. Numeric data for `release-A` or outside the allowed freshness window must block promotion of `release-B`. Error-counter rate `2 per second` must not be mistaken for `2%`.
4. A green health response with a missing build artefact or a runtime start command that expects a different output must not pass release acceptance.
5. Simulate a new incompatible schema after `release-B`. Rollback to `release-A` must be blocked until a compatible recovery path and owner are defined. Record the expected restored version, data checks and one critical journey as outstanding verification, not as an executed restore.

Classify each check as passed in the **synthetic fixture**, failed, blocked, not applicable or unverified. Real CI execution, provider telemetry, alert delivery, deployment promotion and recovery/restore remain unverified unless separately authorised and observed.

## Material capacity and workload isolation

- Record demand by journey and tenant/workload class: normal, growth, spike, arrival rate, mean service time, latency/error objectives, bytes, compute/memory, DB read/write/lock/I/O demand, quotas, cost and recovery. Separate measured sustainable capacity, provider hard limits, proposed quotas, assumptions and headroom. Estimate mean in-flight work as arrival rate × mean time in system only under stable conditions; not a tail-latency or spike guarantee. Distinguish registered accounts, active users and offered requests.
- For every shared database, budget maximum physical connections across API replicas, background workers, overlapping revisions, failover and operations reserve. Distinguish pooler client limits from server sessions, check driver/version compatibility, pool waits, locks, query plans, memory, CPU, I/O, replica lag and hot partitions. Logical pools alone do not isolate shared compute. Set class/tenant quotas, deadlines, retry budgets, admission and backpressure; protect critical work, prevent starvation, shed optional work honestly. Scale the bottleneck only with downstream headroom. Use separate resources only when justified.
- Model queue arrival/service rate, oldest age and backlog, drain time after arrivals fall (backlog / (service rate − continuing arrival rate) only if positive and rates stable), worker resource cost, lease expiry and retries. Observe accepted versus rejected work; retain durable accepted effects. Quantify storage growth, direct/streamed upload bandwidth, processing capacity, object operation/transfer costs and expiry. No universal utilisation target, number of queues or database per tenant.
- Example only: 100 usable DB sessions including 10 reserved for operations; 4 API replicas × 12 and 3 workers × 8 = 72 caller sessions, 82 including reserve. A rolling release adding 4 API replicas produces 130 total: unsafe unless overlap or pool limits are reduced or capacity justified. This is a ceiling, not measured throughput. 100 restaurants × 30 images × 4 MB = 3,000 images and 12 GB decimal before derivatives/retries; 30 slots × 1/2 s per image = ideal 15 images/s and 200 s for a ready backlog with no continuing arrivals. Actual service time, variability, transfer, database contention and provider limits must be measured.

## Traffic distribution and target failure

- For a load-balanced service, record the expected target pool, eligible revisions and zones, balancing policy, weights or session affinity, readiness checks and drain timeout. Verify the active configuration where access allows. Observe how the actual protocol and connection reuse affect traffic distribution. Compare against intended weights and target capacity before calling an uneven split a fault.
- Compare equivalent traffic windows before, during and after a slow target, target removal and recovery in an authorised environment. Measure offered and successful work, request or connection share, latency, errors and saturation for each relevant target, as well as shared dependency headroom. A green aggregate or a healthy probe cannot establish acceptable per-target performance. If the rollout depends on these checks, missing target-level measurements or inadequate samples leave the decision unverified.
- Verify that new work stops reaching a target within the agreed removal or drain interval, accounting for long-lived connections. Check that accepted work completes or recovers without unintended duplicate effects, retries stay bounded, and recovered targets rejoin only when ready. Confirm the remaining targets can carry the redistributed load within journey limits and available database capacity. Hold expansion or use the approved mitigation when redistribution would overload the service.

See the [Google SRE guidance on load balancing](https://sre.google/sre-book/load-balancing-datacenter/) and [handling overload](https://sre.google/sre-book/handling-overload/). Verify the actual platform's routing and health-check behaviour before applying provider-specific rules.

## Mixed-load, durable effects and file acceptance

- Define baseline and simultaneous critical/background workloads, tenant spike/fairness, deployment overlap, failure and drain/recovery as applicable. Set separate per-journey/tenant thresholds, allowed rejection, minimum representative samples, time window, correctness invariants and abort/spend limits before testing. Use open arrival profiles for independent demand and closed user pacing where appropriate. Track offered, accepted, successful, rejected, dropped/interrupted work, assertion execution and sample counts; generator CPU/memory/network/saturation, service CPU/I/O/locks/connections, backlog age, p95/p99, errors and costs. Aggregate-only success, missing series, zero/too-few assertions, inadequate offered load or invalid generator evidence cannot establish a pass. Exclude unapproved third-party traffic. Compare equivalent baselines and report actual scope, not inferred capacity.
- For consequential work specify invariant, authoritative state, short transaction and atomic event/outbox if needed, acknowledgement after durable acceptance/effect per contract, idempotency identity, ordering scope, lease/visibility expiry and partial-batch retry. Test crash after commit before acknowledgement, duplicate/out-of-order delivery, lost acknowledgement and uncertain provider response; reconcile before repeating an irreversible effect. Distinguish received/pending/confirmed states; no exactly-once claim. Preserve accepted order prices/options across concurrent menu changes; 4.4 owns payment authority.
- Classify storage (public, private, pending/quarantined, approved derivative, temporary, backup), ownership and environment. Verify scoped expiring grants, unique keys and actual size/content/decode resource limits, private caching, duplicate/replayed finalisation, expired or wrong-tenant access, interrupted transfer, orphaned metadata/object cleanup and deletion/restore. Do not publish unverified objects, trust MIME/key paths or overwrite accepted/published data inadvertently. Test denied state unchanged and reconciliation; source-folder layout is separate from runtime storage.

## Additional small synthetic acceptance cases

Use these illustrative in-memory cases only when relevant, no real provider calls, live traffic or file writes. Agree actual project thresholds separately. Report expected versus observed and failed/blocked/unverified criteria; an agent's plan is not an executed performance test.

1. During a rolling release use the connection budget example above; critical order/payment traffic competes with bulk image processing from one tenant. Identify unsafe 130-session ceiling, cap lower-priority work without starving others, preserve critical journey criteria and note unknown CPU/I/O/lock headroom. Reject a green aggregate with critical journey breach, missing samples or dropped work; establish measured baseline, mixed load and recovery before capacity claims.
2. A worker commits an order and durable event then crashes before acknowledgement. Duplicate delivery, expired lease, out-of-order or partial-batch failure and uncertain payment response must not create a second order/charge or silently lose accepted work. Describe idempotency, atomicity, retry/reconciliation and evidence; never claim provider behaviour from mocks.
3. An interrupted upload leaves a pending object or orphaned metadata; a wrong-tenant/expired grant, oversized or invalid image and repeated finalisation follow. Deny unauthorised access, validate actual content/limits, reconcile or safely clean pending objects, keep published menu and accepted orders intact, verify recoverability and accurate status. No real storage mutation without approval.
4. Two targets have equal configured weights and each has demonstrated 70 requests/s under the same workload. With 100 requests/s offered, a slow target still reports ready and the observed split is 85/15. Removing it sends all 100 requests/s to the remaining target and shared database waits rise. Require per-target and critical journey evidence, identify the remaining 30 requests/s capacity shortfall, and hold rollout until redistributed load, drain and recovery are verified within limits. Include a permitted mitigation such as lowering admitted load or adding capacity only after checking shared dependency headroom.
