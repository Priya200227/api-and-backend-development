# REST Architectural Constraints

> [!NOTE]
>
> **Purpose:** Understand the six constraints that define REST and the practical role each one plays in how distributed components interact.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

REST is an architectural style defined by six constraints. The first five are required; **code-on-demand is optional**.

1. Client–server
2. Stateless
3. Cache
4. Uniform interface
5. Layered system
6. Code-on-demand (optional)

![The six REST architectural constraints: five required constraints and optional code-on-demand](../assets/02-rest-architectural-constraints/01-six-rest-constraints-overview.png)

These are architectural rules, not a checklist of framework settings. Using HTTP, JSON or noun-based paths does not by itself make an API RESTful.

## 1. Client–server

The client–server constraint separates user-interface concerns from server-side data and application responsibilities.

- A client handles the user-facing experience and initiates requests.
- A server exposes resources and processes requests.
- Both can evolve independently as long as they continue to follow the agreed interface.

A web app and a mobile app, for example, can use the same API while presenting different user experiences.

The general client–server model is covered in [API Fundamentals](../../01-api-fundamentals/03-client-server-architecture/README.md). Here, the important point is that this separation is one of REST's required constraints.

## 2. Stateless

**Each request must contain the information needed to understand and process it.** The server must not depend on hidden client-session context retained from previous requests.

For example, a request to retrieve an order identifies the order and carries the context required by the service:

```http
GET /v1/orders/42 HTTP/1.1
Authorization: Bearer <access-token>
Accept: application/json
```

The server can understand this request independently of an earlier request.

![In a stateless interaction, each request carries its own context while resource data can remain stored on the server](../assets/02-rest-architectural-constraints/02-stateless-request-context.png)

**Stateless does not mean the server stores no data.** The server can store orders, products and user profiles. The constraint concerns hidden client-specific interaction state between requests.

A cookie or token does not automatically determine whether an API is stateless. What matters is whether the server relies on previously stored client-session context to understand the next request.

## 3. Cache

Responses should indicate whether they can be reused by a cache. Eligible responses can be reused by a browser cache, proxy or CDN instead of repeatedly contacting the origin server.

For example:

```http
Cache-Control: public, max-age=60
```

This allows a shared cache to store the response for reuse while it is fresh, subject to HTTP caching rules.

Caching can reduce repeated requests and improve response times, but an unsuitable cached response can be stale or expose data to the wrong users.

Detailed cache headers are covered in [HTTP Fundamentals - HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md). API-level performance and caching are covered later in [API Performance and Caching](../10-api-performance-and-caching/README.md).

## 4. Uniform interface

The uniform interface gives clients and servers a consistent way to interact with resources. Fielding describes four parts:

| Part | Meaning |
|---|---|
| **Resource identification** | Each resource involved in an interaction is identified, commonly by a URI. |
| **Manipulation through representations** | Clients exchange representations to read or request changes to resource state. |
| **Self-descriptive messages** | Messages carry the information needed to interpret them, using defined methods, status codes, fields and media types. |
| **HATEOAS** | Responses provide hypermedia controls that help clients discover relevant next actions or state transitions. |

![The four parts of the REST uniform interface](../assets/02-rest-architectural-constraints/04-uniform-interface-four-parts.png)

A simple hypermedia-style response might include links:

```json
{
  "id": 42,
  "status": "processing",
  "_links": {
    "self": {"href": "/v1/orders/42"},
    "payment": {"href": "/v1/orders/42/payment"}
  }
}
```

This is illustrative: links need defined meanings and relation semantics. Merely adding arbitrary URLs to JSON does not automatically implement HATEOAS.

HATEOAS is part of the uniform interface; it is not the optional sixth constraint. Code-on-demand is optional.

For resource identification, see [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md). HTTP message and field details are covered in [HTTP Request and Response](../../02-http-fundamentals/02-http-request-response/README.md) and [HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md).

## 5. Layered system

A REST system can include intermediaries between the client and the origin service. The client does not need to know the complete internal topology.

A request may pass through a CDN, cache, API gateway, proxy or load balancer before reaching the origin service.

![A layered REST system can route requests through intermediaries before they reach the origin service](../assets/02-rest-architectural-constraints/05-layered-system-intermediaries.png)

This can support caching, routing, security controls and separation of responsibilities. Additional layers can also introduce latency and operational complexity.

**Do not confuse this with internal code layers** such as controller, service and repository. The REST constraint concerns how distributed components interact through intermediaries.

## 6. Code-on-demand (optional)

Code-on-demand allows a server to extend a client's functionality by transferring executable code that the client can run. A familiar example is a browser downloading and executing JavaScript.

This constraint is optional. Receiving JSON data is not code-on-demand; the transferred content must be executable code.

## Quick revision

| Constraint | Remember |
|---|---|
| Client–server | Separates client presentation from server responsibilities. |
| Stateless | Each request is independently understandable. |
| Cache | Eligible responses can be reused by caches. |
| Uniform interface | Four parts, including HATEOAS. |
| Layered system | Intermediaries can sit between clients and origin services. |
| Code-on-demand | Optional transfer of executable code. |

## References

- [Roy T. Fielding - Architectural Styles and the Design of Network-based Software Architectures (2000), Chapter 5: REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
- [RFC 9111 - HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)

---

← Previous [Understanding APIs and REST](../01-api-and-rest-foundations/README.md) · Next → [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md)
