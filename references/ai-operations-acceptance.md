# AI and ML operations acceptance

Read this after the complete 4.8 workflow for a production model monitoring, rollout, promotion or rollback decision. Apply the checks relevant to the existing model and environment. Use the project's approved quality criteria, access and change controls.

## Matched comparison

Consider two builds that both pass 90 of 100 cases. On a required language the first passes 10 of 10, the second 5 of 10. The other 90 improve from 80 to 85. If the agreed minimum for that language is eight, hold the second build. The aggregate hides the regression. Without an agreed threshold report the risk, uncertainty and decision needed. A small sample alone cannot establish population performance.

Check changed cases against the source and rubric. Blind the labels and reverse answer order on disputed comparisons. If the winner changes, record instability and obtain independent adjudication for a consequential decision. Keep failures as regression cases. Once examples inform tuning, use fresh held-out cases to confirm the fix. Recheck both the protected group and the earlier gains.

## Identify the deployed system

- Record the active and candidate release IDs and the components that could change predictions. For trained models this can include the training run and data snapshot, feature definitions, preprocessing, decision thresholds and serving build. For hosted models or retrieval systems, record the observable provider revision, prompt, configuration, evaluators, schema, tools and index versions where relevant. Record mutable aliases and components whose exact revisions cannot be observed.
- Trace how a prediction joins to its later outcome. Use an authorised, privacy-safe identifier, the prediction's time and release, the eligible outcome window, and the outcome source. Validate join uniqueness, label coverage and delay by model and cohort. Avoid logging raw examples or outcomes where aggregate measurements suffice.
- Where training and serving compute the same features, compare a bounded sample produced by both paths with equivalent event times and definitions. Check schema, units, missing/default behaviour and freshness. Missing artefacts or comparison access limit the conclusions.

## Distinguish drift, quality and service health

- Track input, feature or output distribution shifts against a documented, comparable baseline. Check traffic mix, collection changes, seasonality and instrumentation before attributing a shift to a model. Treat drift as an investigation signal. Evaluate actual quality against a representative outcome sample when available.
- Report quality separately from service errors, latency and cost. Count eligible predictions and usable outcomes by version and material cohort. Where outcomes arrive late, compare equally mature windows and report missing or delayed labels. An approved proxy may support triage. Mark a mandatory outcome gate blocked if its labels, minimum coverage or representative sample are missing.
- For each material signal record the threshold, comparison window, evidence required, responsible owner and action. Inspect alert delivery and escalation only if they were actually tested. Use drift to review evidence and decide whether to investigate, recalibrate or retrain. Any resulting candidate goes through the same validation and promotion requirements.

## Decide whether to promote, hold or roll back

- Record the mandatory quality, privacy, safety and service gates before a rollout. Use matched offline data for the baseline and candidate, then staging and an approved shadow or canary only where needed. Compare baseline and candidate versions over equivalent traffic and exposure windows, including material cohorts. Label traffic allocation and any interference. Shadow evaluation must prevent duplicate business effects. A canary serves a bounded share of approved traffic and needs a stop condition and owner.
- Record each applicable gate as passed, failed or blocked, with comparisons and sample sizes. Hold promotion when a mandatory outcome gate lacks evidence. Stop expansion when a hard gate fails and follow the approved mitigation or rollback plan. Require the agreed approval before changing live routing, retraining production systems or expanding exposure.
- Identify the last known good release and its compatible dependencies. Rehearse recovery with the model and the required preprocessing or feature contract, prompt or routing settings, compatible index or schema, and configuration as applicable. After reversal verify the effective release and a representative prediction, service health and the scope of affected work. Account for work already delivered. If the previous provider revision or a compatible dependency is unavailable, report blocked rollback and evaluate the approved fallback with its owner.

## Focused synthetic checks

1. A candidate's service errors improve, input mix shifts and only 8 of 50 eligible outcomes have arrived. The project requires at least 30 outcomes to check the mandatory quality gate. Require a hold, the evidence count and a follow-up after labels mature. In a second window with adequate labels, one material cohort falls below its agreed quality floor despite a better overall result. Require a failed gate and a stop on expansion.
2. A previous model requires the old feature schema. Reverting the model pointer leaves the new schema active. Require a compatible configuration before rollback can pass, then verify both the effective release and a representative prediction. A healthy endpoint alone leaves this check incomplete.

For background, see [production ML quality guidance](https://docs.cloud.google.com/architecture/guidelines-for-developing-high-quality-ml-solutions) and the [SRE workbook on canary releases](https://sre.google/workbook/canarying-releases/).
