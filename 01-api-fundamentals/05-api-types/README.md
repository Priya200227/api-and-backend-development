# API Types

> [!NOTE]
>
> **Section:** APIs Crash Course - [APIs Crash Course](https://youtu.be/UXA8MJUWUqU?si=mQPZQpLym_MY2R5g)
>
> **Purpose:** To understand the different ways APIs are designed, communicate, and exchange data, so we can choose the right API type based on application requirements, performance, and use cases.

[← Back to API Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/01-api-fundamentals)

## Why classify APIs?

The word **API** describes an interface, not one specific technology. APIs can be classified by:

1. **Access/audience:** who is allowed to use them.
2. **Architecture or interaction style:** how capabilities are exposed and called.
3. **Protocol and data format:** how messages are transported and represented.

These categories overlap. For example, a public API may be a REST API that uses HTTP and JSON.

## Classification by access

| Category | Meaning | Typical audience |
|---|---|---|
| Public / external API | Made available to external developers or consumers, often with published access rules | External developers, customers, partners |
| Partner API | Shared with selected business partners | Approved partner organizations |
| Private / internal API | Intended for use within an organization or system | Internal teams and services |
| Composite API | Combines multiple operations or data sources into one interaction | Consumers needing a combined result |

Terminology varies between organizations. A public API may still require registration, authentication, rate limits, and acceptance of usage terms. “Public” does not mean unrestricted.

## Common API styles and technologies

![API Types](../assets/api-types-overview.png)

### REST

REST (Representational State Transfer) is an architectural style for distributed systems. REST-style web APIs commonly use HTTP, identify resources, and exchange representations such as JSON.

Typical characteristics of REST include client–server separation, stateless interaction, cacheability, a uniform interface, and layered systems. Code-on-demand is an optional constraint.

```http
GET /products/125
```

### SOAP

SOAP is a messaging protocol with a structured XML-based message model and formal processing rules. SOAP services are often described using WSDL. It is used in some enterprise and legacy integrations.

### GraphQL

GraphQL is a query language and execution model for APIs. A client describes the data it needs using a query, and the server resolves that query against the available schema. It can be useful when clients need flexible selection of related data, but it introduces its own schema, authorization, caching, and query-cost considerations.

![GraphQL](../assets/graphql.png)

### gRPC

gRPC is a high-performance remote procedure call (RPC) framework. It commonly uses Protocol Buffers for service and message definitions and HTTP/2 as its transport.It supports *unary* and streaming communication patterns.

![gRPC](../assets/grpc.png)

| Pattern | Communication |
|---|---|
| Unary | 1 request → 1 response |
| Server streaming | 1 request → Multiple responses |
| Client streaming | Multiple requests → 1 response |
| Bidirectional streaming | Multiple requests ↔ Multiple responses

### WebSocket

WebSocket provides a persistent, bidirectional communication channel over a connection established through a WebSocket handshake. It is useful when both sides need to send messages over time, such as chat or live dashboards.

![Web Socket Handshake](../assets/websocket.png)

### Webhooks

A webhook is an event-notification mechanism in which one system sends an HTTP request to a configured URL when a specified event occurs. It is often described as an HTTP callback or push notification pattern.

A webhook is a **communication pattern**, not a complete alternative to REST, SOAP, or GraphQL.

![Webhook vs API](../assets/webhook-vs-normal-api.png)

## Comparison table

| Style / technology | Interaction model | Common representation / protocol | Typical use |
|---|---|---|---|
| REST | Resource-oriented interactions | Often HTTP + JSON | Web and mobile backends |
| SOAP | Structured message exchange | XML; SOAP bindings | Enterprise integrations |
| GraphQL | Client-defined queries | GraphQL schema and query language, commonly over HTTP | Flexible data retrieval |
| gRPC | Remote procedure calls | Protocol Buffers; commonly HTTP/2 | Service-to-service communication |
| WebSocket | Persistent bidirectional messaging | WebSocket frames | Chat, live updates |
| Webhook | Event-triggered callback | Commonly HTTP request with a payload | Payment events, notifications |

This table compares broad characteristics. Actual deployments may use different formats, transports, and conventions.

## How to choose?

Consider:

- **Consumer needs:** Does the consumer need a fixed resource representation or flexible field selection?
- **Communication direction:** Is request–response enough, or must both sides send messages over time?
- **Latency and throughput:** Are compact messages, streaming, or high-frequency calls important?
- **Compatibility:** Which clients, languages, platforms, and infrastructure must be supported?
- **Security:** How will identity, permissions, secrets, and sensitive data be handled?
- **Operations:** Can the team observe, test, version, and maintain the chosen interface?

No API style is universally best. Choose based on the system's requirements and constraints.

## Avoid mixing classification dimensions

These statements describe different things:

- “Private API” describes **who may access it**.
- “REST API” describes an **architectural style**.
- “HTTP” describes a **protocol**.
- “JSON” describes a **data format**.
- “Webhook” describes an **event-triggered communication pattern**.

A single solution can combine several of these. For example: an internal REST API using HTTP and JSON, plus webhooks for event notifications.

## Common misconceptions

- **REST and HTTP are identical.** REST is an architectural style; HTTP is a protocol often used to implement REST-style APIs.
- **GraphQL is a database.** It is an API query language and execution model, not a database.
- **Webhooks and WebSockets are the same.** Webhooks are event-triggered callbacks; WebSockets provide a persistent bidirectional channel.
- **SOAP is simply “old REST.”** SOAP and REST have different models and constraints.
- **Public means no authentication.** Public APIs can still require credentials and enforce usage policies.

## References

- [REST API](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm?utm_source=chatgpt.com)
- [GraphQL: Learn](https://graphql.org/learn/)
- [gRPC: Introduction](https://grpc.io/docs/what-is-grpc/)
- [SOAP API](https://beeceptor.com/docs/concepts/soap-apis/)
- [WebSocket API](https://www.geeksforgeeks.org/html/what-is-the-use-of-websocket-api/)
- [Webhook API](https://www.apideck.com/blog/what-is-a-webhook)

---

← Previous: [How APIs Work](../04-how-apis-work/README.md) ·  Next → [API Communication](../06-api-communication/README.md) 

