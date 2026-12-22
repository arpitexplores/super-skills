# Measuring a journey across systems

Use the relevant checks after the selected workflow when evidence crosses a system boundary or a performance change affects a user outcome. Keep a simple metric, private edit or search visibility report within its own scope.

## Decide what would change the decision

Start with the user's objective and the outcome they can verify. A successful application, a qualified enquiry, an accessible answer or a fulfilled order may matter more than repeat visits. Keep distinct goals separate. Define the eligible unit, start, confirmed end, exclusions, failure states, follow-up window, time zone, source of truth and owner. Agree a meaningful improvement and what must not get worse. Reuse existing evidence before recommending collection or tools. Honour a decision against tracking.

## Trace one outcome

1. Map the shortest relevant journey from the initiating action through any redirects, embedded checkout, app links, provider callbacks or offline steps to durable confirmation, the user's visible result and the report. At each boundary identify the permitted evidence, expected state, timestamp, minimum fields, key and expected count. A collection response alone cannot establish processing or a successful customer outcome.
2. Follow a permitted synthetic example. Keep one logical action identity across retries and separate attempt identifiers where supported. Check domain linking, attribution loss during redirects, app installed or absent, interruption, cancellation, duplicate delivery, delayed confirmation and reversal where relevant. Verify one intended effect per successful action, safe recovery and the correct final report after processing. A lost referral parameter can change attribution while the order succeeds.
3. Exercise refusal and withdrawal separately from acceptance. Check capture, onward transmission and reports against the applicable choices. Keep necessary transaction evidence separate from optional analytics. Avoid linking identities across consent, account or tenant boundaries. Never reconstruct opted-out users. Minimise retention, use redacted evidence and confirm masking before considering session replay.
4. Record actual versus expected results at each tested boundary and the first evidenced divergence. If a provider is opaque, name the last confirmed step and the next evidence needed. Do not turn a proposed test into a verified diagnosis.

## Reconcile before interpreting

- Align dates, currencies, status definitions, filters, data maturity and counting units. Separate sessions, people, devices, accounts, attempts, transactions and fulfilments. Check sampling, suppression, bot traffic, test records and channel coverage. Distinguish missing, delayed, withheld and measured zero.
- Reconcile unique keys before and after a join. Aggregate one-to-many lines or refunds to the agreed unit before combining totals. With comparable sets A and B and known overlap M, report M shared, A minus M only on the first side and B minus M only on the second. Verify both totals. Without a lawful, reliable match the overlap is unknown. A difference in totals cannot locate a loss.
- Keep initial confirmations, later cancellations, full and partial refunds, chargebacks and net value distinct. Use a stated cut-off. Recompute combined rates from eligible totals. Separate provider credit, self-reported discovery, unattributed outcomes and incremental effect. A conversion cannot be credited to every channel and then summed. Use agreed costs and value for any return estimate.
- When tracking falls but confirmed outcomes hold, check measurement first. If both fall, compare demand and eligibility, friction, accessibility, terms and service failures on equivalent segments. Look for changed source mix, release timing or reporting configuration before blaming a design or channel.

### Correct a published total

Define what one row represents. Scope the identifier to its source, account, event type and revision where appropriate. Compare relevant fields such as currency and amount after normalising units. Separate delivery metadata from meaning. A second payment with its own reference is valid even when the amounts match.

Suppose one shop reports sale A twice for £40 and later reports A for £55. Another shop also uses A for £20. Count the exact retry once. Keep the second shop separate. Neither arrival time nor the larger amount proves a correction. Flag the disputed sale, retain the last verified report with a warning and check the authorised transaction history. If £55 replaces £40 the combined gross changes from £60 to £75. A separate refund needs its own reference, sign and period under the reporting policy.

Preserve the source and reason, rebuild only affected periods and dependent totals, then replay the correction to check it has no second effect. Reconcile old and new figures including any cohort or rate denominator. Identify who needs a corrected copy. Obtain authority before republishing.

## Compare actual performance

| Evidence | Compare | Watch for |
| --- | --- | --- |
| Web | Real-user loading, interaction and layout stability at the 75th percentile by device, page and period. Reproduce bottlenecks in controlled lab runs. | Origin-wide figures, overlapping rolling windows or different test conditions can mask a regression. |
| Native app | Time to usable screen and completed task, cold and warm starts, crashes, hangs and unresponsive sessions by build, OS and device. | Normalise by appropriate exposure, check diagnostic coverage and compare like releases. Web timings cannot establish native speed. |
| Service and user journey | Time from original action to visible confirmation, tail latency, failures and abandoned or unresolved attempts. Where authorised, trace network, queue, database and provider delays. | Successful responses alone exclude users who timed out. Use the existing request latency guidance for a slow operation. |

Prioritise harm even when headline averages improve. Give the smallest next test, metric, safety limit, owner and review trigger. Before expanding a trial check assignment balance, exposure, viable sample, comparable follow-up, instrumentation and concurrent changes. For sparse traffic consider usability observations, support evidence or a phased comparison. State uncertainty. Pause or reverse within authority when safeguards fail. Agree a review point based on risk and the product cycle. Do not initiate spend, tracking, contact or recurring work from a recommendation.
