# HTTP Overview

> [!NOTE]
>
> **Section:** HTTP 1 vs HTTP 2 vs HTTP 3 - [YouTube Video](https://youtu.be/UMwQjFzTQXw?si=DH3TQj8jFs9E_bs9)
>
> **Purpose:** Understand HTTP as the Web's application-layer request-response protocol, how clients and servers exchange messages, why HTTP is stateless, how applications create continuity using cookies and sessions, and how HTTP/1.0 through HTTP/3 evolved to improve connection use and transport performance.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## 1. What is HTTP?

**Hypertext Transfer Protocol (HTTP)** is a stateless, application-layer protocol for distributed information systems. It defines shared semantics for requests and responses between clients and servers.

HTTP is used by browsers, mobile apps, backend services, command-line tools, API clients, and many other programs.

HTTP defines the meaning of:
- **Methods:** what operation the client intends, such as `GET`, `POST`, or `DELETE`.
- **Request targets:** which resource or target is addressed.
- **Status codes:** the outcome of the request.
- **Headers:** metadata and control information.
- **Message content:** optional representation data sent with a request or response.

The HTTP version determines how messages are framed and mapped onto the underlying transport. HTTP/1.1 uses a textual message format; HTTP/2 and HTTP/3 use binary framing while retaining HTTP semantics.

![HTTP purpose and core model](../assets/01-http-overview/01-http-purpose.png)

## 2. Why HTTP exists

Different programs need a common way to request resources, submit data, and communicate outcomes without needing to know each other's internal implementation.

HTTP provides a common vocabulary and interaction model across platforms and programming languages.

Its main capabilities include:

- **Interoperability:** a Python client, browser, mobile app, or another backend service can communicate with a compatible server.
- **Standard request semantics:** methods communicate the intended operation.
- **Explicit outcomes:** status codes distinguish successful, redirected, client-error, and server-error responses.
- **Metadata and control:** headers communicate content types, caching rules, authentication data, and other message information.
- **Content negotiation:** clients and servers can agree on suitable representations, such as JSON, HTML, or images.
- **Extensibility:** new header fields, methods, and protocol capabilities can be introduced while retaining the shared model.

HTTP also works with intermediaries such as proxies, gateways, and caches. These can add routing, security, and performance features without requiring every client to understand the server's internal architecture.

## 3. Client-server model

![HTTP client-server model](../assets/01-http-overview/02-client-server-model.png)

An **HTTP client** is a program that sends HTTP requests. An **HTTP server** accepts requests and sends HTTP responses.

A typical interaction:

1. The client constructs a request containing a method, target URI, headers, and possibly a body.
2. The request is transmitted to the server through the network.
3. The server interprets the request and determines how to handle the target resource.
4. The server may execute application logic, access a database, or call another service.
5. The server returns an HTTP response containing a status code, headers, and possibly a body.
6. The client interprets the response.

A server may sit behind a **reverse proxy**, **API gateway**, **CDN**, or **load balancer**. These intermediaries can route, cache, filter, or distribute traffic without changing the fundamental HTTP request-response model.

The client and server are software roles, not necessarily separate physical machines. The same program can act as a client for one connection and a server for another.

## 4. HTTP is stateless

HTTP is defined as a **stateless application-level protocol**. This means that the meaning of each request can be understood independently; the server is not required by HTTP to remember the previous request in order to interpret the current one.

This is a protocol design property. It does **not** mean that a server has no memory, that TCP connections are never reused, or that web applications cannot remember users.

### 4.1 What does stateless mean?

Imagine a client sends these two requests:

```http
GET /users/42 HTTP/1.1
Host: api.example.com
Authorization: Bearer <access-token>
```

```http
GET /orders?user_id=42 HTTP/1.1
Host: api.example.com
Authorization: Bearer <access-token>
```

Each request carries the information needed to understand it:
- The target resource or operation.
- The relevant method.
- Any required authentication credentials.
- Other headers or parameters needed for processing.

The server should not need to infer the meaning of the second request merely from the fact that the first request happened earlier.

HTTP's statelessness applies to request semantics. Reusing a TCP connection does not make HTTP stateful: multiple independent requests can travel over the same connection.

### 4.2 Why was statelessness useful?

**1. Independent request processing**

A request can be interpreted without reconstructing a conversation history. This simplifies the protocol and makes individual requests easier to reason about.

**2. Easier horizontal scaling**

A service can run on multiple application-server instances. Because a request carries the context required for its interpretation, a load balancer can route successive requests to different healthy instances without relying on one specific server's in-memory conversation state.

This is not automatic: applications that use server-side sessions must make that session state available to whichever instance receives the next request, for example through a shared session store or an appropriate routing strategy.

**3. Better intermediary compatibility**

Proxies and gateways can forward requests, reuse connections, and distribute traffic without needing to reconstruct a client's application conversation. This is one reason HTTP's stateless design works well with intermediary infrastructure.

**4. Simpler recovery and retries**

Independent requests are easier to retry or replay when the method and operation semantics allow it. However, statelessness does **not** make every operation safe to retry. A payment or order-creation request can produce duplicate effects unless the application uses idempotency controls.

**5. Reduced protocol-level session coupling**

The protocol does not require a server to maintain a dedicated conversational state for every client. This can simplify server design and resource management. Applications may still store user, workflow, or business state where needed.

### 4.3 Stateless protocol does not mean stateless application

Web applications often need continuity: login state, shopping carts, user preferences, and multi-step workflows.

Applications implement that continuity with additional mechanisms:

| Mechanism | What it contributes |
|---|---|
| Cookies | Small pieces of state sent by the browser with matching requests. |
| Session identifier | A token or identifier that lets the application locate session data. |
| Server-side session store | Stores data associated with a session, such as a login state or cart. |
| Authentication token | Carries or references information used to authenticate a request. |
| Database | Persists business data across requests and application restarts. |

For example, after login, a server may issue a cookie containing a session identifier. The browser sends that cookie on subsequent matching requests. The application uses the identifier to retrieve session data.

The continuity is provided by the application and its state-management mechanisms-not by HTTP remembering the previous request.

![Stateless HTTP and application-managed state](../assets/01-http-overview/08-http-statelessness.png)

**Remember:** HTTP is stateless at the protocol level; applications can build stateful experiences on top of it.

## 5. HTTP and HTTPS

- **HTTP** defines application-level request and response semantics.
- **HTTPS** is HTTP communication protected by TLS.
- **TLS** provides confidentiality and integrity and authenticates the server when certificate validation succeeds. TLS can also support client-certificate authentication when configured.

HTTPS protects data in transit, but it does not make an application automatically secure. Authorization, input validation, secure cookie settings, secret handling, and sound application design are still necessary.

Related Computer Networking notes: [TLS and Security](https://github.com/Priya200227/computer-networking/tree/main/06-security)

## 6. HTTP versions at a high level

HTTP has evolved to improve connection efficiency, message framing, and concurrent data transfer. The core HTTP semantics-methods, status codes, header fields, and resource meaning-remain shared across versions, but the transport and framing mechanisms differ.

| Version | Transport mapping | Main characteristics |
|---|---|---|
| HTTP/1.0 | Usually TCP | Non-persistent connections by default; one exchange commonly used one connection. |
| HTTP/1.1 | TCP | Persistent connections by default; textual message format; chunked transfer coding. |
| HTTP/2 | TCP (commonly with TLS) | Binary framing, multiplexed streams, HPACK header compression. |
| HTTP/3 | QUIC over UDP | Multiplexed QUIC streams, HTTP/3 frames, QPACK header compression, TLS 1.3 integrated into QUIC. |

### HTTP/1.0

![HTTP 1.0 connection model](../assets/01-http-overview/04-http-1-0.png)

- Connections are generally short-lived by default.
- A client commonly opens a TCP connection for a request and the connection is closed after the response.
- Some implementations used non-standard or negotiated keep-alive extensions, but persistence was not the default model.

**Main limitation:** repeated TCP connection establishment adds latency and overhead when a page needs many resources.

### HTTP/1.1

![HTTP 1.1 connection model](../assets/01-http-overview/05-http-1-1.png)

- Persistent connections are the default.
- Multiple request-response exchanges can reuse one TCP connection.
- The `Host` header supports virtual hosting.
- Chunked transfer coding allows message content to be sent without knowing its full size in advance.

HTTP/1.1 can also support pipelining, where multiple requests are sent without waiting for each response. However, responses on a connection must remain ordered, and practical browser use of pipelining has been limited.

**Main improvement:** connection reuse reduces repeated TCP setup cost.

**Remaining limitation:** ordinary HTTP/1.1 request-response exchanges on one connection are not independently multiplexed. Pipelining can suffer from application-level head-of-line blocking because responses must be delivered in request order.

### HTTP/2

![HTTP 2 multiplexing](../assets/01-http-overview/06-http-2.png)

- Uses a binary framing layer instead of HTTP/1.1's textual message syntax.
- Multiplexes multiple independent streams over one TCP connection.
- Uses HPACK to compress header fields.
- Frames belonging to different streams can be interleaved.

**Main improvement:** multiple concurrent streams can share one TCP connection, reducing the application-level ordering bottleneck found in HTTP/1.1.

**Important limitation:** HTTP/2 still uses TCP. TCP delivers an ordered byte stream, so packet loss can delay delivery of data for all HTTP/2 streams sharing that TCP connection. This is commonly described as TCP-level head-of-line blocking.

### HTTP/3

![HTTP 3 QUIC streams](../assets/01-http-overview/07-http-3.png)

- Maps HTTP semantics onto QUIC.
- QUIC runs over UDP and provides reliable, ordered delivery within each stream.
- Supports multiple concurrent streams.
- Integrates TLS 1.3 into the QUIC transport handshake.
- Uses QPACK for header compression.

**Main improvement:** loss affecting one QUIC stream does not create TCP-level head-of-line blocking across all other streams in the same connection.

HTTP/3 does **not** mean HTTP data is sent unreliably. QUIC provides reliable delivery for each stream. UDP is the underlying datagram transport used by QUIC, not a replacement for QUIC's reliability mechanisms.

## 7. Where HTTP sits in the network stack

![HTTP position in network stack](../assets/01-http-overview/03-http-network-stack.png)

HTTP is an **application-layer protocol**. It relies on lower layers to deliver data between networked systems.

| Layer | Relevant technologies | Role in an HTTP exchange |
|---|---|---|
| Application | HTTP | Defines request/response semantics and message content. |
| Transport | TCP or QUIC over UDP | Provides transport delivery, connections or streams, and port-based communication. |
| Internet | IP | Provides logical addressing and routing between networks. |
| Link | Ethernet, Wi-Fi | Delivers frames across the local network link. |

### HTTP version mapping

- **HTTP/1.1:** HTTP → TCP → IP → Ethernet / Wi-Fi.
- **HTTP/2:** HTTP/2 → TCP → IP → Ethernet / Wi-Fi.
- **HTTP/3:** HTTP/3 → QUIC → UDP → IP → Ethernet / Wi-Fi.

This is a conceptual stack. QUIC implements transport functions such as stream multiplexing, reliability, congestion control, and TLS integration above UDP. HTTP/3 must not be described as running directly on TCP or directly on UDP without QUIC.

### Connect this to Computer Networking

You have already studied the lower-layer concepts that make an HTTP request possible. Revisit them in this order:

| Networking concept | Why it matters to HTTP | Your notes |
|---|---|---|
| DNS | Resolves the hostname in a URL to an IP address. | [DNS](https://github.com/Priya200227/computer-networking/tree/main/04-dns) |
| TCP and UDP | TCP carries HTTP/1.1 and HTTP/2; UDP carries QUIC for HTTP/3. | [Transport Layer](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer) |
| IP addressing and routing | Moves packets between the client and server networks. | [IP Addressing & Routing](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing) |
| Ethernet and Wi-Fi | Carry frames over the local link. | [Network Fundamentals](https://github.com/Priya200227/computer-networking/tree/main/01-network-fundamentals) |
| TLS | Protects HTTPS traffic. | [Security](https://github.com/Priya200227/computer-networking/tree/main/06-security) |
| Proxies and load balancers | Intercept, route, cache, or distribute HTTP traffic. | [Application Traffic & Reliability](https://github.com/Priya200227/computer-networking/tree/main/08-application-traffic-and-reliability) |

## 8. Typical HTTP use cases

HTTP is not limited to loading web pages. It is a general-purpose application protocol used wherever software needs a standard way to request, submit, or receive information.

### 8.1 Web page and asset delivery

A browser requests HTML, CSS, JavaScript, images, fonts, and other resources from web servers. The browser then interprets the returned representations and builds the page.

### 8.2 Web APIs and backend integration

Frontend applications, Python scripts, mobile apps, and backend services call HTTP APIs to retrieve or modify application data.

Examples:
- Fetch customer or product information.
- Create an order.
- Update a profile.
- Retrieve analytical results from a backend service.

### 8.3 Form submissions and data ingestion

HTTP requests can submit form data, JSON payloads, or uploaded files. Backend systems use these requests to accept registrations, feedback, documents, and data from external sources.

### 8.4 File upload and download

HTTP supports transferring files and other representations. Applications can upload images, CSV files, reports, and documents, or download generated exports and static assets.

### 8.5 Service-to-service communication

Backend services use HTTP APIs to communicate across application boundaries. For example, an order service may call a payment service or an inventory service.

### 8.6 Caching and content delivery

HTTP cache-control metadata allows browsers, proxies, and CDNs to reuse eligible responses. This can reduce repeated origin requests, network traffic, latency, and server workload.

### 8.7 Event streams and incremental responses

HTTP can carry long-lived or incremental response streams, such as Server-Sent Events (SSE) and streamed model output. These use cases still depend on the relevant application and protocol mechanisms; they are not simply ordinary one-shot JSON responses.

**The key idea:** HTTP provides a common communication foundation for web content, APIs, file transfer, backend integration, caching, and streaming.

## 9. Common misconceptions

- **HTTP is a programming language.** It is a protocol.
- **HTTP always means plaintext.** HTTPS uses HTTP semantics over TLS-secured communication.
- **HTTP is only for browsers.** Scripts, mobile apps, and backend services use it too.
- **HTTP is stateful because a TCP connection stays open.** Connection persistence is a transport/connection-management detail; HTTP request semantics remain stateless.
- **Stateless means the application cannot remember users.** Applications can use cookies, session IDs, tokens, and databases to maintain application state.
- **HTTP/2 removes all head-of-line blocking.** It removes HTTP/1.1's response-ordering bottleneck through multiplexing, but TCP-level loss can still block delivery across streams.
- **HTTP/3 runs directly over UDP.** HTTP/3 uses QUIC over UDP; QUIC provides the transport features HTTP needs.
- **HTTP/3 is unreliable because UDP is unreliable.** QUIC adds reliable, ordered delivery per stream on top of UDP datagrams.

## References

### Standards and specifications

- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9112 - HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html)
- [RFC 9113 - HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html)
- [RFC 9114 - HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)
- [RFC 9000 - QUIC: A UDP-Based Multiplexed and Secure Transport](https://www.rfc-editor.org/rfc/rfc9000.html)
- [RFC 9001 - Using TLS to Secure QUIC](https://www.rfc-editor.org/rfc/rfc9001.html)

### Explanations

- [MDN - An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)
- [MDN - Connection management in HTTP/1.x](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Connection_management_in_HTTP_1.x)

---

← Previous [HTTP Fundamentals](../README.md) · Next → [HTTP Request and Response](../02-http-request-response/README.md)
