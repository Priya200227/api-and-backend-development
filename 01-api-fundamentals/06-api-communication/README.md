# API Communication

> [!NOTE]
>
> **Section:** APIs Crash Course – API Fundamentals
>
> **Purpose:** Understand how clients and services exchange data, coordinate work, and deliver events through synchronous and asynchronous communication.

[← Back to API Fundamentals Repository](../README.md)

## What is API communication?

API communication describes how a consumer and provider exchange requests, responses, messages, or event notifications.

The communication approach affects:
- Whether the caller waits for a result.
- Which component initiates communication.
- Whether messages are buffered.
- Whether multiple consumers can react independently.
- How delays, retries, failures, and duplicate messages are handled.

Do not confuse a communication pattern with an API architecture or a transport protocol:

| Concept | What it describes | Example |
|---|---|---|
| Architectural style | Constraints for designing an interface/system | REST |
| Protocol | Rules for transferring data | HTTP, AMQP |
| Communication pattern | How components coordinate an interaction | Request–Response, Publish–Subscribe |
| Programming model | How code handles waiting and concurrency | Synchronous or asynchronous I/O |

![API communication hierarchy](../assets/api-communication-hierarchy.png)

## Communication patterns

```text
Communication Patterns
│
├── Synchronous Communication
│   └── Request–Response
│
└── Asynchronous Communication
    ├── Message-Based Communication
    ├── Event-Driven Architecture
    │   └── Publish–Subscribe
    └── Message Queues
```

This is a learning hierarchy, not a rigid taxonomy. Message queues are one common form of message-based communication, and publish–subscribe is a messaging pattern often used to implement event-driven systems. Real systems can combine these approaches.

## 1. Synchronous communication

In synchronous request–response communication, a caller sends a request and waits for the corresponding result.

![Synchronous request response](../assets/sync-request-response.png)

### Request–Response flow

1. The client sends a request.
2. The server receives and processes it.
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

**Example:** A client requests `GET /products/123` and receives product details.

**Common characteristics**
- Direct request and corresponding response.
- Simple interaction model.
- Caller generally needs the result before completing the interaction.
- Caller may experience latency or timeout while waiting.

### Synchronous communication vs synchronous code

These are related, but not identical.

- **Synchronous communication** describes an interaction where the caller waits for the result.
- **Synchronous code** describes an execution path where a function call blocks that path until it completes.
- An HTTP request can be sent using either synchronous or asynchronous client code.

An asynchronous HTTP client can still use the HTTP request–response pattern. The code may await the response without blocking the entire application thread.

## 2. Asynchronous communication

In asynchronous communication, the sender can hand off work without waiting for the receiver to finish processing it.

A broker, queue, or event platform may sit between sender and receiver. This can reduce direct dependencies and help services process work independently.

### 2.1 Message-based communication

Components exchange messages through a messaging mechanism. A message may contain a command, a task, or information for another component.

![Asynchronous message based communication](../assets/async-message-queue.png)

**Example:** A report-generation API accepts a job, places a message on a queue, and returns a job identifier. A worker processes the job later.

Message-based communication can use:
- Point-to-point queues.
- Publish–subscribe topics.
- Request–reply messaging.
- Other broker-based delivery patterns.

### 2.2 Event-driven architecture (EDA)

Event-driven architecture is a design approach in which components produce and react to events.

An **event** records that something happened. Examples:
- `OrderPlaced`
- `PaymentSucceeded`
- `InventoryUpdated`
- `CustomerRegistered`

![Event driven publish subscribe](../assets/event-driven-pub-sub.png)

A producer publishes an event. Interested consumers receive it and react independently. The producer does not need to know every consumer.

**Benefits**
- Loose coupling between services.
- Independent consumers.
- Easier addition of new event subscribers.

**Challenges**
- Eventual consistency.
- Duplicate delivery and idempotency.
- Ordering and retries.
- Schema evolution and observability.

### 2.3 Publish–Subscribe (Pub/Sub)

Publish–Subscribe is a messaging pattern commonly used in event-driven systems.

- **Publisher:** sends a message or event.
- **Topic:** named channel to which messages are published.
- **Broker:** routes messages to subscribers.
- **Subscriber:** receives messages for topics it subscribes to.

For example, when `OrderPlaced` is published, inventory, notification, and analytics services may all receive the event.

Pub/Sub is not a separate alternative to event-driven architecture: it is one way to implement event distribution within an event-driven system.

### 2.4 Message queues

A message queue stores messages until a consumer is ready to process them.

Typical flow:
1. A producer sends a message to a queue.
2. The broker stores the message.
3. A consumer receives and processes it.
4. The message is acknowledged according to the broker's delivery rules.

**Common use cases**
- Background jobs.
- Email and notification processing.
- Order fulfillment.
- Workload buffering during traffic spikes.

A queue is commonly used for point-to-point work distribution, where a message is typically processed by one competing consumer. Exact behavior depends on the messaging technology and configuration.

## Synchronous vs asynchronous communication

| Aspect | Synchronous | Asynchronous |
|---|---|---|
| Waiting | Caller waits for a result | Sender need not wait for processing |
| Coupling | Often more direct | Can be more decoupled |
| Timing | Result expected during interaction | Processing or result may happen later |
| Typical mechanism | Request–Response | Queue, broker, event topic |
| Example | Fetch product details | Process an order in background |

Neither approach is universally better. Choose based on whether the caller needs an immediate result, how long the work takes, and how independently components should operate.

## Streaming and real-time communication

Streaming and real-time mechanisms are related to communication patterns, but they do not belong exclusively under synchronous or asynchronous messaging. Their behavior depends on the protocol and application design.

![Streaming and real time mechanisms](../assets/streaming-realtime-mechanisms.png)

### Streaming

Streaming delivers data incrementally over time rather than waiting for one complete response.

Examples:
- Large data transfers.
- Live feeds.
- Incremental AI model output.

### WebSocket

WebSocket provides a persistent, bidirectional communication channel. After the connection is established, both client and server can send messages.

Typical use cases:
- Chat applications.
- Live dashboards.
- Collaborative editing.
- Real-time notifications.

### Server-Sent Events (SSE)

SSE lets a server send a stream of events to a browser over an HTTP connection. It is server-to-client; the browser uses a separate mechanism to send data back.

### WebRTC

WebRTC provides real-time peer-to-peer communication capabilities, commonly used for audio, video, and data exchange. It is not simply another name for WebSocket.

## Comparison of common mechanisms

| Pattern / mechanism | Main idea | Typical example |
|---|---|---|
| Request–Response | Request followed by a direct response | Fetch a product |
| Message Queue | Buffer work for later processing | Generate a report |
| Event-Driven | Components react to events | `OrderPlaced` |
| Publish–Subscribe | Distribute a message to multiple subscribers | Notify inventory and analytics |
| Streaming | Deliver data incrementally | Live data feed |
| WebSocket | Persistent, bidirectional channel | Live chat |
| SSE | Persistent server-to-client event stream | Live status updates |
| WebRTC | Real-time peer communication | Video call |

These mechanisms can be combined. For example, an API can accept an order through request–response, publish an `OrderPlaced` event, and let independent consumers process it asynchronously.

## Example: order processing

1. The client sends an order request to the Order API.
2. The API validates the request and accepts the order.
3. The Order service publishes an `OrderPlaced` event.
4. The Inventory service consumes the event and updates stock.
5. The Notification service sends a confirmation.
6. An Analytics consumer records the event.

The initial API request does not need to wait for every downstream action to finish. The system must define what “accepted” means and how failures in downstream processing are handled.

## Common misconceptions

- **Asynchronous means real-time.** No. Async describes coordination and waiting; it does not guarantee low latency.
- **Every HTTP request is synchronous.** No. HTTP request–response can be implemented with synchronous or asynchronous client code.
- **Pub/Sub and event-driven architecture are synonyms.** No. Pub/Sub is a messaging pattern; event-driven architecture is a broader design approach.
- **A message queue and Pub/Sub are identical.** No. They are different messaging patterns, although some platforms support both.
- **WebSocket and Webhook are interchangeable.** No. WebSocket is a persistent bidirectional connection; a webhook is an event-triggered HTTP callback.
- **A broker guarantees exactly-once processing.** No. Delivery and processing guarantees depend on the platform, configuration, and application design.

## References

- [Communication design patterns for backend development – GeeksforGeeks](https://www.geeksforgeeks.org/system-design/communication-design-patterns-for-backend-development-1/)
- [REST API examples, uses, and challenges – Postman](https://blog.postman.com/rest-api-examples/)
- [WebSocket API – MDN](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [Server-Sent Events – MDN](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)

---

← Previous [API Types](../05-api-types/README.md) · Next → [HTTP Fundamentals](../../02-http-fundamentals/README.md)
