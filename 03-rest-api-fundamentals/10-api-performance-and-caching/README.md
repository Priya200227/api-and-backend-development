# API Performance and Caching

> [!NOTE]
>
> **Section:** *REST API Design Like a Senior Engineer* — By System Design Lab (45:38–47:19: HTTP caching; 57:58–1:01:22: consumer-first design, related data and field selection).
>
> **Purpose:** Understand how API caching can reduce repeated work and how consumer-focused response design can reduce unnecessary network requests and data transfer.
>
> **Scope:** This chapter applies caching and response-shaping ideas to REST API design. Detailed HTTP caching headers are already covered in [HTTP Fundamentals — HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md). Collection pagination is covered in [Collection Queries and Pagination](../06-collection-queries-and-pagination/README.md).

[← Back to REST API Fundamentals](../README.md)

## Overview

API performance is affected by more than server execution time. Repeated network round trips, transferring unnecessary data and doing the same work repeatedly can also make an API feel slow.

This chapter focuses on two practical design choices:

- **Caching:** reuse a response when it is still suitable, instead of fetching the same data again.
- **Consumer-focused responses:** return the data a client needs for a particular use case without forcing many follow-up requests or sending large amounts of irrelevant data.

## 1. Caching: reuse responses carefully

A **cache** stores a previously received response so it can be reused for a later request when the HTTP caching rules allow it. A private cache is dedicated to one user; a shared cache can serve multiple users, such as a CDN or proxy cache.

Caching is useful when the same representation is requested repeatedly and does not change on every request. Examples include public product details, images, public reference data and other relatively stable content.

Personalized responses need more care:

- `public` can allow a response to be stored by shared caches. Use it only when sharing that representation is appropriate.
- `private` prevents a shared cache from storing the response, while still allowing a private cache such as a user's browser to store it.
- `no-store` tells caches not to store the response.

Do not mark user-specific data as publicly cacheable simply to improve performance. Cache directives are not a substitute for authorization or privacy controls.

### Freshness and revalidation

There are two common ways a client can reuse a stored response:

- **Freshness:** `Cache-Control: max-age=...` allows a stored response to be reused for its freshness lifetime without contacting the server.
- **Revalidation:** an `ETag` lets a client ask whether its stored representation is still current using `If-None-Match`. If unchanged, the server can return `304 Not Modified` without sending the representation again.

![Freshness and conditional revalidation](../assets/10-api-performance-and-caching/01-cache-freshness-and-revalidation.png)

The exact header rules and request/response examples are covered in [HTTP Headers — Caching](../../02-http-fundamentals/05-http-headers/README.md#9-caching-headers-cache-control-etag-and-conditional-requests). This chapter focuses on deciding when caching is appropriate.

## 2. Design responses around the consumer

Start with what the client needs to display or do. Do not automatically expose a database-shaped response or make the client fetch every related item separately.

### Avoid unnecessary follow-up requests

Imagine a feed showing ten posts, each with an author's name and a like count. One design might request the posts first, then make separate requests for each author's details and likes. That can create many sequential round trips — the **N+1 request problem**.

A consumer-focused endpoint such as `GET /feed` can return the post data together with the small author and like summaries that the feed always displays. The client can follow a link or request the full related resource when it actually needs more detail.

![N plus one requests versus a consumer-focused feed response](../assets/10-api-performance-and-caching/02-consumer-focused-response-shape.png)

This is a design trade-off, not a rule to embed everything. Large or rarely used related data can make the response unnecessarily heavy. Prefer a small summary for information the view consistently needs, and use identifiers or links for details that can be fetched separately.

### Avoid over-fetching

**Over-fetching** happens when an API returns much more data than a client needs for its current use case. For example, a compact image grid may need only a post ID and image URL, not the full caption, comments and author profile.

Some APIs provide fixed response views, field selection or an `include` option. These are API-specific features, not universal REST requirements. Keep the supported response choices understandable and documented.

A smaller response is not automatically a faster design in every situation: extra requests, server work and client complexity also have costs. Choose a response shape that fits the consumer's use case, then measure its effect.

## Quick revision

- Cache reusable responses, but choose cache directives according to whether data is public or user-specific.
- `max-age` controls freshness; ETags support revalidation when a stored response may have changed.
- Design responses around what the client needs, rather than exposing database tables directly.
- Avoid N+1 follow-up requests and unnecessary response fields.
- Do not embed every related resource; return useful summaries and link to details where appropriate.
- Pagination is covered separately in [Collection Queries and Pagination](../06-collection-queries-and-pagination/README.md).

## References

- [RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [HTTP Fundamentals — HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md#9-caching-headers-cache-control-etag-and-conditional-requests)
- [Google API — Partial Responses](https://developers.google.com/webmaster-tools/v1/how-tos/performance)
- [System Design Lab — REST API Design Like a Senior Engineer](https://youtu.be/BvtIqaiabJA) (45:38–47:19 and 57:58–1:01:22)

