# Project budget planning

Use this guidance when cost can change the project's scope, architecture or operating plan.

- Carry forward an agreed budget and confirm what it covers. Distinguish a planning target from a hard limit. If no budget is agreed, estimate a realistic range for viable options using current prices, expected usage and project constraints. State assumptions and flag missing prices or usage evidence.
- Separate one-off and recurring costs. For an existing project, compare current spend with the projected bill and show the expected increase or saving. Count shared charges and usable credits once. Call out variable charges, taxes and costs of running both setups during a transition where they could affect the decision.
- Show what would change the cost and whether plausible increases together could exceed the budget. Explain what the user gains or gives up by changing scope, capacity, services or architecture. Recommend an option and when to review the spend. Let the user decide whether to keep the budget, change it or change the plan before making commitments.

## Estimate recurring work before building

For material polling, jobs or paid calls, trace one result from trigger to settlement. Count active callers, frequency, duration, work per call and overlapping schedules. Include SDK retries, queue redelivery and work left after cancellation. Compare normal activity with a plausible burst or outage. Check deadlines, quotas, backpressure and recovery before treating a bound as feasible.

For example, a queue allows two deliveries. Each delivery permits two handler calls and the SDK allows two retries after each initial call. That permits up to 2 × 2 × 3 = 12 network attempts if all layers can exhaust their allowances. A shared cap of four total attempts changes that bound. Check how the provider charges failed or repeated calls. Do not assume twelve charges or twelve completed outcomes.

## Distinguish savings from spare capacity

- Compare the current setup, tuning it and credible alternatives under the same constraints. Check the actual plan, region, date, currency and billing period. Trace transfer direction, request rounding, storage minimums, idle capacity and overlap where material. Include development, previews, observability, support, migration and retirement costs that change the decision.
- Reprice the shared bill with and without the change. A plan costs 80 for up to 1,000 units, then 0.10 per extra unit. Dropping from 1,200 to 900 saves 20 and frees 100 included units. If another workload grows by 200 in both scenarios, the saving becomes 30. Check when credits expire, commitments renew or the next tier changes the result.
- For prepaid resources show cash due and cost allocated to the period separately. State what can be retired, by when, and the break-even condition over the user's horizon. Compare cost per accepted outcome at equivalent quality and demand, including rejections, retries and work that finishes later. Without accepted outcomes the unit cost is undefined. Verify realised savings against comparable bills.

## Check a hard spending limit

Distinguish a target that warrants an alert from a ceiling that must hold. Verify the provider's enforcement scope, reporting lag, reset boundary, exemptions and treatment of in-flight work. Prefer an adequate native control. If necessary, bound units before dispatch across all callers, reserve for concurrent and uncertain charges and reconcile them before reuse. Test near the limit, including delayed records, restarts and failure of the control. Protect already accepted obligations. If exposure cannot be bounded, keep the dependent paid step on hold and offer a lower-risk option. Do not impose that stop on a flexible target.
