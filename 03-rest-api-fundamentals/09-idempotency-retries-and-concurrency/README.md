# Idempotency, Retries and Concurrency

> [!NOTE]
>
> **Section:** REST API Design Like a Senior Engineer — [System Design Lab](https://youtu.be/BvtIqaiabJA?si=fWE1yQrZGV4gH2iT) (1:12:59–1:18:42: duplicate requests, idempotency keys and lost updates).
>
> **Purpose:** Understand how APIs prevent duplicate effects when requests are retried and how conditional updates protect resources when multiple clients edit them at the same time.

[← Back to REST API Fundamentals](../README.md)

## Overview

A request can reach the server and change data even when the client never receives the response. The client may see a timeout and send the request again. Without a suitable design, the same action could happen twice.

A different problem occurs when two clients read the same resource, make separate changes and then save. The later update can accidentally overwrite the earlier one.

This chapter covers three practical ideas: **idempotency keys**, **safe retry behaviour**, and **conditional updates using ETags and `If-Match`**. The definition of HTTP method idempotency is already covered in [HTTP Fundamentals — HTTP Methods](../../02-http-fundamentals/03-http-methods/README.md).

## 1. The duplicate-request problem

Imagine a client submits a payment:

```http
POST /payments
Content-Type: application/json

{
  "order_id": 501,
  "amount": 2500
}
```

The server creates the payment, but the response is lost. The client cannot tell whether the payment was processed, so it may retry. If the server treats the retry as a new operation, it could create a second payment.

A timeout does **not** prove that the server did nothing. The request may have completed even though its response did not reach the client.

## 2. Idempotency keys

For an operation that must safely support retries, an API can accept an **idempotency key**: a unique value created by the client for one logical action and reused for every retry of that action.

Example:

```http
POST /payments
Idempotency-Key: "8e03978e-40d5-43e8-bc93-6894a57f9324"
Content-Type: application/json
```

The server records the key with enough context to recognize the operation and its result. A typical design:

1. First request with a new key: process the operation and store its outcome.
2. Retry with the same key and same request: return the stored outcome instead of performing the operation again.
3. Same key with a different request: reject it rather than treating it as the original action.
4. Same key while the first request is still running: return a documented in-progress/conflict response or otherwise coordinate the duplicate.

![Idempotency key prevents duplicate effects when a request is retried](../assets/09-idempotency-retries-and-concurrency/01-idempotency-key-and-retry-flow.svg)

**Design points:** keys should be unique per logical action, scoped to the caller and operation, and retained for a documented period. The API should explain its key format, expiry and duplicate-request behaviour. A key does not provide protection unless the server actually implements and documents this behaviour. The current IETF draft suggests `422 Unprocessable Content` when a key is reused with a different request fingerprint and `409 Conflict` while the original request is still running; these are draft recommendations, not universal API behaviour.

> [!IMPORTANT]
> An idempotency key does not create literal exactly-once network delivery. It helps the server produce a once-only effect for a particular key within the API's defined scope and retention period.

**Current standards note:** As of December 2026, `Idempotency-Key` is described in an active IETF Internet-Draft (`draft-ietf-httpapi-idempotency-key-header-09`, published 21 November 2026), not a finalized RFC. Treat it as an evolving specification and follow the behaviour documented by the API you use.

## 3. Retry requests carefully

Retries can help with temporary network failures or service interruptions, but they can also increase load or repeat side effects.

A practical client policy should:

- Retry only when the failure may be temporary and the operation is safe to repeat, or the API explicitly supports idempotency keys.
- Set a timeout and a limit on attempts or total retry time.
- Use increasing delays (**exponential backoff**) with random variation (**jitter**) instead of retrying immediately.
- Respect `Retry-After` when the server provides it, and follow the API's retry guidance.
- Do not repeatedly send an unchanged request after a validation or authorization error.

The exact retryable responses depend on the API and its documentation. Do not assume every `5xx` response, timeout or `4xx` response should be retried automatically.

## 4. Prevent lost updates with ETags and `If-Match`

Idempotency keys prevent duplicate effects from the same logical request. They do not stop two different clients from overwriting each other's changes.

An API can use an **ETag** as a version identifier for a representation. A client sends the ETag it received in an `If-Match` header when it updates the resource.

Example:

```http
GET /documents/42
```

```http
HTTP/1.1 200 OK
ETag: "v7"
```

The client later sends an update using that version:

```http
PUT /documents/42
If-Match: "v7"
Content-Type: application/json
```

The server applies the update only if the current representation still matches `"v7"`. If another client has already changed it, the condition fails and the server responds with `412 Precondition Failed`. The client should fetch the latest representation, reconcile its change and submit an updated request. Treat the ETag as an opaque validator: `"v7"` is only an example, not a required numbering format.

![ETag and If-Match prevent one client from overwriting a newer update](../assets/09-idempotency-retries-and-concurrency/02-etag-if-match-prevent-lost-updates.svg)

Related status codes:

| Status | Meaning in this situation |
|---|---|
| `412 Precondition Failed` | The supplied `If-Match` condition did not match the current resource version. |
| `428 Precondition Required` | The server requires a conditional request, but the client did not provide the required precondition. |
| `409 Conflict` | The request conflicts with the resource's current application state; the API should explain how to resolve it. |

See [HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md) for the general ETag and conditional-header concepts, and [Validation and Error Handling](../05-validation-and-error-handling/README.md) for consistent API error responses.

## Quick revision

- A timeout does not tell the client whether the server completed the operation.
- Reusing one idempotency key for one logical action lets a supporting API recognize retries.
- Do not retry non-idempotent operations blindly; use a documented idempotency mechanism.
- Backoff, jitter, timeouts and retry limits reduce retry pressure.
- ETag plus `If-Match` detects stale updates and helps prevent lost updates.
- Idempotency handles duplicate requests; conditional updates handle competing changes.

## References

- [RFC 9110 — HTTP Semantics, idempotent methods and conditional requests](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 6585 — 428 Precondition Required](https://www.rfc-editor.org/rfc/rfc6585.html)
- [IETF Internet-Draft — The Idempotency-Key HTTP Header Field, draft-09](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header-09)
- [Amazon Builders' Library — Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

