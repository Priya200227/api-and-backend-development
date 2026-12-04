# REST Architectural Constraints

> [!NOTE]
>
> **Section:** 9 Must-Know REST API Design Principles - [By ByteMonk](https://youtu.be/pJ83mmqcvoQ?si=gPtItpGSWgbWlPe2) , REST API Design Like a Senior Engineer - [By System Design Lab](https://youtu.be/BvtIqaiabJA?si=fWE1yQrZGV4gH2iT)
>
> **Purpose:** Understand the six architectural constraints that define REST, why each one exists, how they shape resource interactions and system architecture, and the benefits and trade-offs they introduce.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

REST (Representational State Transfer) is an architectural style defined by a set of constraints. These constraints shape how components interact in a distributed system. They are not a checklist of coding conventions or a particular framework configuration.

> [!IMPORTANT]
>
> An *architectural constraint* is a design-level rule that shapes how a software is structured and how its components communicate.

Roy T. Fielding derives REST by combining architectural styles and adding constraints that support scalability, visibility, reliability, independent evolution, and efficient interaction across the Web. The six constraints are:

1. Client-server
2. Stateless
3. Cache
4. Uniform interface
5. Layered system
6. Code-on-demand - **optional**

The first five are required by Fielding's REST style. Code-on-demand is the only optional constraint. The uniform interface also contains four specific interface constraints, including hypermedia as the engine of application state (HATEOAS).

![The six REST architectural constraints: five required constraints and optional code-on-demand](../assets/02-rest-architectural-constraints/01-six-rest-constraints-overview.png)

> [!IMPORTANT]
> 
> A system does not become fully RESTful simply because it uses HTTP, JSON, stateless requests or noun-based URLs. REST is defined by the constraints working together. In particular, the uniform-interface constraint includes HATEOAS; it is not just a convention of naming endpoints.

## 1. Client-server constraint

The client-server constraint separates **user-interface concerns** from **data-storage and server-side processing concerns**.

- The **client** handles the user-facing experience and initiates requests.
- The **server** exposes resources and handles the data and application responsibilities behind the interface.
- The client does not need to know how the server stores or processes its data. The server does not need to know how the client presents that data.

This separation allows clients and servers to evolve independently. For example, a web application and a mobile application can use the same API while maintaining different user interfaces.

### Why this constraint matters

| Benefit | Explanation |
|---|---|
| **Separation of concerns** | Presentation logic is separated from data and service responsibilities. |
| **Independent evolution** | The client and server can be changed separately when the API contract remains compatible. |
| **Client portability** | Different clients can consume the same service. |
| **Server simplicity** | The server does not need to implement every presentation concern of every client. |

This builds on the general client-server model introduced in [01 - API and REST Foundations](../01-api-and-rest-foundations/README.md). Here, the important point is that this separation is one of REST's architectural constraints, not merely a common way to deploy an application.

## 2. Stateless constraint

**Every request must contain the information required to understand and process it.** The server must not depend on hidden client-specific session context retained from previous requests.

For example, a request to retrieve an order should identify the target order and include the request context required by the service. The server should not need to remember what the client requested in an earlier interaction to understand the current request.

```http
GET /v1/orders/42 HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer <access-token>
```

A later request is independently understandable. It might be handled by a different server instance without needing a session record held by the previous instance.

![In a stateless interaction, each request carries its own context while resource data can remain stored on the server](../assets/02-rest-architectural-constraints/02-stateless-request-context.png)

### Stateless does not mean the server stores no data

This distinction is essential:

| State type | Example | Is it allowed? |
|---|---|---|
| **Resource state** | An order record, product details or a user's saved profile in a database. | Yes. The server can store and manage resource state. |
| **Client/session interaction state** | A server-side session record that remembers which step a particular client reached and is required to interpret its next request. | This conflicts with the strict REST stateless constraint. |
| **Request context** | The target URI, method, headers, credentials and any representation needed for the current operation. | The request carries the information needed to process it. |

A cookie or token does not automatically make an API stateful or stateless. What matters is whether the server must rely on hidden, previously stored client-session context. For example, an opaque session ID that points to a server-side session record is a common stateful pattern. A credential sent with each request can be compatible with stateless interaction, provided the request is independently understandable.

### Benefits and trade-offs

**Benefits:** requests can be understood independently, partial failures are easier to recover from, and servers do not need to retain per-client interaction context between requests. This can simplify scaling across multiple server instances.

**Trade-off:** requests may repeat information that could otherwise have been kept in a server-side session, increasing the amount of data transferred. Clients also have more responsibility for maintaining their application state.

## 3. Cache constraint

A response should indicate whether it can be reused by a cache. If a response is cacheable, a client cache or an intermediary cache can reuse it for a later equivalent request instead of always contacting the origin server.

A cache can exist in a browser, a reverse proxy or a content delivery network (CDN). Caching can reduce repeated network communication, response latency and load on the origin service.

### A simple HTTP example

A public product catalogue might return:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: public, max-age=60
ETag: "catalog-v4"

{"products": [{"id": 42, "name": "Keyboard"}]}
```

In this example:

- `Cache-Control: public` indicates that a shared cache may store the response, subject to HTTP caching rules.
- `max-age=60` gives the response a freshness lifetime of 60 seconds.
- `ETag` is a validator that can help a cache check whether a stored representation is still current.

A fresh cached response can be reused without contacting the origin. When it is no longer fresh, a cache may validate it with the origin before deciding whether it can reuse the stored response.

![A cache checks for a reusable response, contacts the origin on a miss or when validation is needed, and reuses eligible responses](../assets/02-rest-architectural-constraints/03-cacheable-responses.png)

### Benefits and trade-offs

| Benefit | Trade-off / risk |
|---|---|
| Fewer repeated requests reach the origin. | A cached response can become stale. |
| Lower latency for cache hits. | Cache rules must respect freshness and validation requirements. |
| Less network traffic and origin load. | Personal or sensitive responses must not be exposed through an inappropriate shared cache. |

Not every response should be cached. The service and HTTP caching rules determine whether a response may be stored and reused. Detailed cache directives and validators are covered in Section 9 - [HTTP Fundamentals - HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md); REST API performance and caching strategies are expanded in [09 - API Performance and Caching](../09-api-performance-and-caching/README.md).

## 4. Uniform-interface constraint

The **uniform interface** is the central constraint that distinguishes REST from many other network-based architectural styles. It gives clients and servers a consistent way to interact with resources, regardless of how those resources are implemented internally.

A uniform interface improves decoupling and visibility: clients can interact through a shared set of interface semantics rather than needing a different custom operation for every server implementation. The trade-off is that a generic interface may be less optimized for a specific application than a purpose-built RPC interface.

Fielding describes four parts of the uniform interface:

![The four parts of the REST uniform interface](../assets/02-rest-architectural-constraints/04-uniform-interface-four-parts.png)

### 4.1 Identification of resources

Each resource involved in an interaction is identified by a resource identifier, commonly a URI in web systems.

For example:

```text
/v1/books/42
```

This identifies the book resource. The identifier refers to the conceptual resource, not to a particular database table or row. Resource modeling and URI design are covered in [03 - Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md).

### 4.2 Manipulation of resources through representations

Clients interact with resources by exchanging **representations** of their state. A representation is a transferable description of a resource; it is not the server's internal object or database record.

For example, a client may receive a JSON representation of a book, or send a representation describing the intended state of a resource. The server interprets the request and applies the corresponding change according to the interface semantics.

The exact representation format is not fixed by REST. JSON is common, but other media types can be used when supported.

### 4.3 Self-descriptive messages

A message must carry enough information for its recipient to understand how to process it, without relying on hidden context from an earlier exchange.

In an HTTP-based API, relevant information can include:

- The request method and target URI.
- Message fields such as `Content-Type` and `Accept`.
- The response status code.
- The representation's media type and other applicable metadata.

For example, `Content-Type: application/json` identifies the format of a JSON request body. A response status such as `200 OK` or `404 Not Found` communicates the result according to HTTP semantics.

This does not mean every message must repeat a complete API manual. It means the message uses defined semantics and metadata so the recipient can interpret it correctly. Message structure and field semantics are covered in [05 - API Request-Response Contract](../05-api-request-response-contract/README.md) and [HTTP Fundamentals - HTTP Request and Response](../../02-http-fundamentals/02-http-request-response/README.md).

### 4.4 Hypermedia as the engine of application state (HATEOAS)

**HATEOAS** means **Hypermedia as the Engine of Application State**.

A server's response provides links or other hypermedia controls that indicate relevant next actions or state transitions. The client follows the controls supplied by the server instead of depending entirely on hard-coded assumptions about the next URI in a workflow.

For example, an order representation might expose links such as:

```json
{
  "id": 42,
  "status": "processing",
  "_links": {
    "self": {"href": "/v1/orders/42"},
    "payment": {"href": "/v1/orders/42/payment"},
    "cancellation": {"href": "/v1/orders/42/cancellation"}
  }
}
```

This is an illustrative hypermedia-style representation. In a real implementation, the media type and link-relation semantics must define what those links mean and how the client can use them. Simply adding arbitrary URLs to a JSON object does not, by itself, establish HATEOAS.

HATEOAS is part of the uniform-interface constraint in Fielding's REST definition. It is not the optional sixth constraint; **code-on-demand** is optional.

## 5. Layered-system constraint

A REST architecture can be composed of multiple layers. A component interacts with the layer immediately in front of it and does not need to know the full internal structure beyond that layer.

A request might travel through:

1. A client.
2. An edge cache or CDN.
3. An API gateway or proxy.
4. A reverse proxy or load balancer.
5. The origin API service.

The client uses the API interface without needing to know which intermediaries are involved or how the origin service is deployed.

![A layered REST system can route requests through intermediaries before they reach the origin service](../assets/02-rest-architectural-constraints/05-layered-system-intermediaries.png)

### Why use layers?

- **Scalability:** intermediaries can distribute requests across multiple origin instances.
- **Caching:** shared caches can reuse eligible responses for multiple clients.
- **Security:** gateways and proxies can enforce policies at system boundaries.
- **Encapsulation:** intermediaries can hide or adapt legacy services and internal deployment details.

**Important distinction:** The layered-system constraint is about the structure of interacting components and intermediaries in the distributed system. An application's internal `controller → service → repository` code organization is a separate software-design pattern; using those three code layers alone does not satisfy the REST layered-system constraint.

The trade-off is that additional intermediaries can introduce processing overhead, latency and operational complexity.

## 6. Code-on-demand constraint (optional)

Code-on-demand allows a server to extend a client's functionality by transferring executable code that the client can run.

A familiar web example is a browser downloading a JavaScript file from a server and executing it to add behaviour to a page. The client does not need to have every piece of that functionality built into its original installation.

![Code-on-demand lets a server deliver executable code that extends the client's capabilities](../assets/02-rest-architectural-constraints/06-code-on-demand-optional.png)

### Why is it optional?

Downloading executable code can make clients simpler and allow functionality to evolve after the client has been deployed. However, it reduces visibility into what the client will execute and introduces additional trust and security considerations.

A REST system can satisfy the REST constraints without using code-on-demand. Receiving JSON data is not code-on-demand: the transferred content must be executable code that the client runs.

## 7. How the constraints work together

The constraints are not independent features to select casually. Together, they shape an architecture in which clients and servers are separated, requests are independently understandable, responses can be cached, interactions use a uniform interface, and intermediaries can participate without requiring every component to understand the entire system.

| Constraint | Main architectural effect | Main trade-off to remember |
|---|---|---|
| Client-server | Separates presentation from server-side data and processing concerns. | Requires a clear interface between the components. |
| Stateless | Makes requests independently understandable and reduces server-held client context. | Requests may repeat context that otherwise could be stored in a session. |
| Cache | Allows eligible responses to be reused, reducing repeated communication. | Reused data can become stale if freshness and validation are handled poorly. |
| Uniform interface | Simplifies and decouples interactions through consistent semantics. | A generic interface may be less efficient than application-specific operations. |
| Layered system | Enables intermediaries for caching, routing, security and encapsulation. | Additional layers can add latency and complexity. |
| Code-on-demand (optional) | Lets servers extend client capabilities after deployment. | Downloaded executable code reduces visibility and requires trust. |

## 8. Common misconceptions

| Misconception | Correct understanding |
|---|---|
| “Stateless means the server stores no data.” | Resource data can be stored on the server. Statelessness concerns hidden client-session context between requests. |
| “A token automatically makes an API stateless.” | The architecture matters. A token that points to server-held session context can still require state between requests. |
| “Caching means every response should be stored.” | Responses must be eligible for reuse; private, sensitive, changing or explicitly non-cacheable responses need suitable controls. |
| “Uniform interface just means using GET, POST, PUT and DELETE.” | It has four parts: resource identification, manipulation through representations, self-descriptive messages and HATEOAS. |
| “Any links in JSON mean HATEOAS.” | Hypermedia controls need defined relation semantics that clients can use to discover state transitions. |
| “A layered application automatically satisfies REST's layered-system constraint.” | The REST constraint concerns component interactions and intermediaries, not merely internal code modules. |
| “Every REST API must use code-on-demand.” | Code-on-demand is optional. |

## 9. Quick revision

- **REST has six architectural constraints.**
- **Five are required:** client-server, stateless, cache, uniform interface and layered system.
- **One is optional:** code-on-demand.
- **Stateless:** every request carries the context required to understand it; the server does not depend on hidden client-session context from earlier requests.
- **Cache:** responses indicate whether they can be stored and reused.
- **Uniform interface:** resource identification, manipulation through representations, self-descriptive messages and HATEOAS.
- **Layered system:** components can communicate through intermediaries without knowing the complete system topology.
- **Code-on-demand:** a server may transfer executable code for the client to run; this is not required.

## 10. Self-check

Try answering these without looking back at the chapter:

1. Why can a REST server store order records but still be stateless?
2. What information allows a cache to decide whether it can reuse a response?
3. What are the four parts of the uniform-interface constraint?
4. Why is adding links to a JSON response not automatically sufficient for HATEOAS?
5. How is the REST layered-system constraint different from a controller-service-repository code structure?
6. Which REST constraint is optional, and why?

## References

### Primary source

- [Roy T. Fielding - Architectural Styles and the Design of Network-based Software Architectures (2000), Chapter 5: Representational State Transfer](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)

### Relevant standards

- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9111 - HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [RFC 8288 - Web Linking](https://www.rfc-editor.org/rfc/rfc8288.html)

---

← Previous [API and REST Foundations](../01-api-and-rest-foundations/README.md) · Next → [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md)

