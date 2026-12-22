# Recovering a provider integration

Use for a concrete connection or incident. For an unfamiliar provider look up only the missing facts in current official guidance for the active version and verify account capabilities within authority. Keep changing limits and setup details in the project.

## Establish the contract

Identify the account, environment, version, permitted operations, authentication and minimum scopes. Check delivery authenticity before trusting a notification. Determine what uniquely identifies a delivery, a business action and a revision. Verify ordering, replay window, acknowledgement deadline, retry behaviour, quota scope, pagination and how to retrieve authoritative state. Do not assume every API exposes each facility.

## Recover without repeating an effect

1. Record accepted work durably before acknowledging it where the protocol permits. Keep sensitive payloads out of logs. Tie attempts to an operation scoped by account, object and intended action or revision. Claim it atomically so concurrent workers cannot both act. A second legitimate operation on the same object still needs to work.
2. Handle an old or conflicting update using the provider's revision rules or a fresh authorised read. Never assume arrival order establishes current state. If evidence conflicts, park the affected operation and continue unrelated work.
3. After a timeout, check the destination using the original reference. If the effect exists, recover its receipt. If absence is confirmed, use the same supported idempotency key within its validity window. If state is uncertain and repetition could cause harm, stop that effect for reconciliation. A local success flag cannot guarantee a remote write.
4. Respect retry guidance and quota scope. Bound attempts and delays, recover missed changes from a safe checkpoint and surface unresolved work to the operator. Recheck the destination and actual effect count.

## Adapt to the provider

- **Shopify.** A cancellation can arrive before the creation notice. Verify the delivery and check current order state before fulfilment. A different delivery ID alone cannot authorise a second shipment. See [webhooks](https://shopify.dev/docs/apps/build/webhooks).
- **Salesforce.** Check the organisation's current allowances, competing jobs and bulk options. If only some records succeed, keep those receipts and retry eligible failures within the remaining budget. See [API usage](https://developer.salesforce.com/blogs/2024/11/api-limits-and-monitoring-your-api-usage).
- **Telegram.** Distinguish incoming update IDs from outgoing message receipts. For polling, advance the offset only past durably handled updates. For webhooks, verify the configured source and handle redelivery. Check the active mode in the [Bot API](https://core.telegram.org/bots/api).

Test duplicate and reordered deliveries, a lost response after a successful write, a genuine second action and a revoked permission. Use synthetic inputs unless live checks are authorised. A mock proves local decisions only.
