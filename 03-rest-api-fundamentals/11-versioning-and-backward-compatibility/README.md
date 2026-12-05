# Versioning and Backward Compatibility

> [!NOTE]
>
> **Section:** [REST API Design Like a Senior Engineer](https://youtu.be/BvtIqaiabJA) — By System Design Lab (1:30:12–1:39:34: versioning, breaking changes, versioning strategies, migration and deprecation).
>
> **Purpose:** Understand when an API change breaks existing consumers, how versioning protects older clients, and how to introduce, migrate and retire API versions responsibly.

[← Back to REST API Fundamentals](../README.md)

## Overview

An API is a contract between a provider and its consumers. Mobile apps, partner integrations and other services may continue using an older contract after the provider has released new functionality.

**API versioning** identifies different editions of that public contract so incompatible changes can be introduced without immediately breaking existing consumers.

Version the contract when necessary—not every internal code change needs a new API version.

## 1. Why version an API?

Imagine an API currently returns a post with a `likes` field. A new product design replaces likes with different `reactions`.

An older client expects `likes`; a newer client expects `reactions`. Changing the existing field in place could break the older client. The provider can expose the new contract as `v2` while keeping `v1` available during migration.

A version is an API contract version. It is not the version of the Python application, database, or FastAPI package.

## 2. Backward-compatible vs. breaking changes

The key question is: **will an existing consumer continue working without being changed?** Judge the change by what the consumer can observe.

![Decision guide for backward-compatible and breaking API changes](../assets/11-versioning-and-backward-compatibility/01-breaking-vs-compatible-changes.svg)

| Change | Usually compatible? | Why |
|---|---|---|
| Add a new endpoint | Yes | Existing endpoints keep their behaviour. |
| Add an optional response field | Usually | A tolerant client can ignore a field it does not use. |
| Add an optional request field | Usually | Existing requests can omit it. |
| Remove or rename an existing field | No | Existing clients may still read or send that field. |
| Change a field's type or meaning | No | Existing client assumptions may no longer be valid. |
| Make an optional request field required | No | Existing requests may no longer be accepted. |
| Add a required header or change established response behaviour | Potentially no | Existing consumers may not send or expect the new requirement. |

Even an additive change can cause problems for strict clients—for example, clients that reject unknown enum values. Compatibility must be considered from the consumer's point of view, not judged only by whether the server code still runs.

## 3. Common versioning approaches

An API must communicate which contract a request uses. Common approaches include:

| Approach | Example | Main trade-off |
|---|---|---|
| URI path | `/v1/orders` | Visible and easy to route, but the version appears in every path. |
| Request header | `API-Version: 2026-01-01` | Keeps paths stable, but clients and intermediaries must handle the header consistently. |
| Query parameter | `/orders?api-version=2026-01-01` | Straightforward to inspect, but mixes contract selection with ordinary query parameters. |
| Media type | Version in the `Accept` media type | Flexible, but less familiar and more complex for many consumers. |

There is no single versioning location mandated for every API. Choose one approach, document it clearly and apply it consistently. For a first API project, a major version in the path (such as `/v1`) is easy to understand and test.

Avoid exposing a new major version for every small addition. Many APIs keep backward-compatible additions within the existing major version.

## 4. Evolve a contract with expand-and-contract

Not every change needs a new version. When the meaning of the data stays the same, a staged migration can let old and new clients coexist:

1. **Expand:** Add the replacement field while continuing to provide the old field.
2. **Migrate:** Update clients and documentation to use the replacement. Monitor adoption where possible.
3. **Contract:** Remove the old field only after consumers have had a clear migration window and usage indicates it is safe.

For example, a response can provide both `text` and `body` during a transition. New clients read `body`; older clients continue reading `text` until the old field is retired.

This approach is not suitable when the meaning itself changes in a way old clients cannot interpret safely. A change from a simple `likes` count to semantically different `reactions`, for example, may need a new contract version.

![Expand-and-contract migration and versioning decision](../assets/11-versioning-and-backward-compatibility/02-expand-contract-and-version-retirement.svg)

## 5. Deprecate before retiring an old version

Do not silently switch off an API version that consumers still use. A responsible retirement process is:

1. Announce the replacement version and explain what consumers must change.
2. Mark the old version as deprecated and publish a migration guide and timeline.
3. Keep the old version working during the announced transition period.
4. Monitor traffic and communicate with remaining consumers.
5. Retire the old version after the migration window and support policy allow it.

Two HTTP response headers can communicate lifecycle information:

- **`Deprecation`** signals that a resource has been or will be deprecated. Deprecation by itself does not change the resource's behaviour.
- **`Sunset`** communicates when the resource is expected to become unavailable. Its date must not be earlier than the deprecation date; it is an expectation, not a guarantee of the exact shutdown time.

These headers communicate lifecycle information; they do not replace clear documentation, release notes or direct communication with API consumers. The exact header details are covered in the HTTP standards references below.

## Quick revision

- Version the **public API contract**, not every internal release.
- Additive changes are often compatible; removing, renaming or changing the meaning/type of an existing field is usually breaking.
- Common version locations are the URI path, request header, query parameter and media type.
- Use expand-and-contract for compatible transitions where the meaning stays the same.
- Use a new contract version when existing clients cannot safely interpret the changed meaning.
- Deprecate, communicate and allow a migration period before retirement.

## References

- [System Design Lab — REST API Design Like a Senior Engineer](https://youtu.be/BvtIqaiabJA) (1:30:12–1:39:34)
- [Google AIP-180 — Backwards Compatibility](https://google.aip.dev/180)
- [Google AIP-185 — API Versioning](https://google.aip.dev/185)
- [RFC 9745 — The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html)
- [RFC 8594 — The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html)
- [HTTP Fundamentals — HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md)
- [API Documentation and OpenAPI](../08-api-documentation-and-openapi/README.md)

