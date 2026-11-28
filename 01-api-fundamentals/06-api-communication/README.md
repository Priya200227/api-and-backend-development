# API Communication

>[!NOTE]
>
>**Section:** []()
>
> **Purpose:** To understand how clients and servers exchange data, how requests and responses are handled, and how different communication patterns (synchronous, asynchronous, real-time, and event-driven) enable efficient interaction between applications and services.

[← Back to API Fundamentals Repository](../README.md)

## What is API communication?

API communication describes how a consumer and provider exchange requests, responses, data, or event notifications.

The communication pattern affects:

- Whether the caller waits for a result.
- Which side initiates communication.
- Whether a connection remains open.
- How events are delivered.
- How failures and delays are handled.

Do not confuse a communication pattern with an API architecture or a transport protocol. For example, request-response is an interaction pattern, HTTP is a protocol, and REST is an architectural style.

![API Communication Patterns](../assets/06-api-communication-pattern.png)

## Request-response communication

In a conventional request-response interaction:

1. A client sends a request.
2. A server processes it.
3. The server returns a response.
4. The client handles the result.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: Request
    Note over S: Process request
    S-->>C: Response
```

This is common in web APIs. The client typically waits for the response to that request, although the application may use asynchronous programming while waiting.

**Important:** “Synchronous request-response” is often used informally to mean the caller waits for the result. It does not necessarily mean the underlying code uses a synchronous programming model.

## Synchronous vs. asynchronous programming

These terms are often mixed with communication patterns, but they describe different aspects.

### Synchronous programming

A caller performs an operation and waits for it to finish before continuing along that execution path.

![Sync vs Async](../assets/sync-vs-async.png)

### Asynchronous programming

A caller can start an operation and continue doing other work while the operation is pending. The result is handled later, for example through an awaited task, callback, or future/promise.

An HTTP request can be made using either synchronous or asynchronous client code. The HTTP protocol itself does not dictate whether the caller's programming thread blocks.

## Event-driven communication

In event-driven systems, components communicate by producing and reacting to events.

An **event** records that something happened, such as:

- `OrderPlaced`
- `PaymentSucceeded`
- `InventoryUpdated`
- `CustomerRegistered`

```mermaid
flowchart LR
    A[Order service] -->|Publishes OrderPlaced| B[Event broker]
    B --> C[Inventory service]
    B --> D[Notification service]
    B --> E[Analytics service]
```

The producer does not need to call every consumer directly. A broker or event platform can distribute events to subscribers.

Benefits can include loose coupling and independent consumers. Challenges include eventual consistency, duplicate delivery, ordering, retries, schema evolution, and observability.

## Publish-subscribe (Pub/Sub)

Publish-subscribe is a messaging pattern in which publishers send messages to a topic or broker, and subscribers receive messages for topics to which they subscribe.

```mermaid
flowchart LR
    P[Publisher] -->|Message to topic| B[Broker / Topic]
    B --> S1[Subscriber A]
    B --> S2[Subscriber B]
    B --> S3[Subscriber C]
```

The exact delivery guarantees depend on the messaging platform and its configuration. Do not assume every message is delivered exactly once or in a particular order.

## Streaming and real-time communication

### Streaming

Streaming allows data to be delivered as a sequence over time rather than as one complete response. It can be useful for large data transfers, live feeds, or incremental results.

![Streaming & Websockets](../assets/streaming-websockets.png)

### WebSocket

WebSocket provides a persistent, bidirectional channel. Both client and server can send messages over the established connection.

Typical use cases include:

- Chat applications.
- Live dashboards.
- Collaborative editing.
- Real-time notifications.

### Server-Sent Events (SSE)

Server-Sent Events allow a server to send a stream of events to a browser over an HTTP connection. The communication is server-to-client; the browser uses a separate mechanism for sending data back.

### WebRTC

WebRTC provides real-time peer-to-peer communication capabilities, commonly used for audio, video, and data exchange. It is not simply another name for a WebSocket connection.

## Comparison of common patterns

| Pattern | Who initiates? | Does caller wait for a direct result? | Typical example |
|---|---|---|---|
| Request-response | Client | Usually yes, at the application level | Fetch a product |
| Asynchronous task | Client starts work; result handled later | Not necessarily | Generate a large report |
| Event-driven | Producer emits an event | No direct response is required | `OrderPlaced` event |
| Publish-subscribe | Publisher sends to a topic | No direct response is required | Multiple services receive an event |
| Streaming | Depends on the stream design | Data arrives incrementally | Live data feed |
| WebSocket | Either side can send after connection | No request-per-message requirement | Live chat |

These categories can overlap. For example, an asynchronous task may be started through a request-response API and later announce completion through an event.

## Choosing a communication pattern

Use request-response when the client needs a direct answer to a specific request.

Consider asynchronous processing when a task is long-running or should not hold a client request open.

Consider event-driven or publish-subscribe communication when multiple independent components need to react to something that happened.

Consider streaming or WebSocket when data needs to be delivered continuously or both sides need to communicate over time.

Also evaluate delivery guarantees, ordering, backpressure, reconnection, security, monitoring, and operational complexity.

## Example: order processing

A customer places an order.

1. The client sends an order request to the order API.
2. The API validates the request and accepts the order.
3. The order service publishes an `OrderPlaced` event.
4. The inventory service receives the event and updates stock.
5. The notification service sends a confirmation.
6. An analytics consumer records the event.

The initial API request does not need to wait for every downstream action to finish. The system must nevertheless define what “accepted” means and how failures in downstream processing are handled.

## Common misconceptions

- **Asynchronous means real-time.** No. Async describes how work is coordinated; it does not guarantee low latency.
- **Every HTTP request is synchronous.** HTTP request-response can be implemented with synchronous or asynchronous code.
- **WebSocket and Webhook are interchangeable.** WebSocket is a persistent bidirectional channel; a webhook is an event-triggered callback, commonly an HTTP request.
- **Event-driven means no APIs.** Event-driven systems can use APIs alongside messaging.
- **A message broker guarantees exactly-once processing.** Delivery and processing guarantees depend on the platform, configuration, and application design.

## References

- [MDN: WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [MDN: Server-Sent Events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Microsoft: Asynchronous messaging options](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/messaging)
- [WebRTC documentation](https://webrtc.org/getting-started/overview)

---

← Previous [API Types](../05-api-types/README.md) · Next → [HTTP Fundamentals](../../02-http-fundamentals/README.md)

