# HTTP Overview

> [!NOTE]
>
> **Section:** [HTTP 1 vs HTTP 2 vs HTTP 3](https://youtu.be/UMwQjFzTQXw?si=DH3TQj8jFs9E_bs9)
>
> **Purpose:**

[← Back to HTTP Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## 1. What is HTTP?

**Hypertext Transfer Protocol (HTTP)** is an application-layer protocol for distributed, collaborative, hypertext information systems. It defines shared semantics for requests and responses between clients and servers.

HTTP is commonly used by browsers, mobile apps, backend services, command-line tools, and APIs.

HTTP defines the meaning of methods, status codes, header fields, and message semantics. The protocol version defines how messages are framed and transported.

![HTTP overview diagram](../assets/01-http-overview.png)

## 2. Why HTTP exists

Applications need a common way to request resources and communicate outcomes across different systems and platforms.

HTTP provides:

- A consistent request–response model.
- Standard methods with defined semantics.
- Status codes to describe outcomes.
- Headers for metadata and control information.
- Content negotiation and representation metadata.
- Extensibility through new fields and methods.

## 3. Client–server model

```mermaid
flowchart LR
    C[HTTP client<br/>Browser / App / Script] -->|HTTP request| S[HTTP server]
    S -->|HTTP response| C
    S <--> D[(Application data / services)]
```

A client constructs a request and sends it toward an origin server. The server interprets the request in relation to the target resource and returns one or more responses.

A server may be behind a reverse proxy, gateway, CDN, or load balancer. Those intermediaries can participate in request processing without changing the fundamental client–server semantics.

## 4. HTTP is stateless

HTTP is defined as a stateless application-level protocol: the semantics of an individual request do not inherently depend on a previous request.

This does **not** mean websites cannot remember users. Applications can maintain state through cookies, session identifiers, authentication credentials, server-side session stores, databases, and other mechanisms.

## 5. HTTP and HTTPS

- **HTTP** is the application protocol.
- **HTTPS** is HTTP communication secured using TLS.
- TLS provides confidentiality, integrity, and authentication of the server (and optionally client authentication), when correctly configured.

HTTPS does not make an application automatically secure. Authorization, input validation, secure session handling, and sound application design are still necessary.

## 6. HTTP versions at a high level

| Version | Key idea |
|---|---|
| HTTP/1.0 | Early widely deployed HTTP version; commonly used separate connections for separate exchanges. |
| HTTP/1.1 | Persistent connections by default and standardized message syntax; widely deployed. |
| HTTP/2 | Binary framing, multiplexed streams, header compression, and other performance improvements while retaining HTTP semantics. |
| HTTP/3 | Maps HTTP semantics onto QUIC, which runs over UDP and provides stream multiplexing and TLS 1.3 integration. |

Do not assume HTTP/2 or HTTP/3 uses the same textual wire format as HTTP/1.1. The semantics are shared, but framing differs.

## 7. Where HTTP sits in the network stack

```mermaid
flowchart TD
    A[Application layer<br/>HTTP]
    B[Transport layer<br/>TCP for HTTP/1.1 and HTTP/2<br/>QUIC over UDP for HTTP/3]
    C[Internet layer<br/>IP]
    D[Link layer<br/>Ethernet / Wi-Fi]
    A --> B --> C --> D
```

This is a simplified conceptual view. HTTP/3 uses QUIC, which incorporates transport functions above UDP; it should not be described as HTTP/3 running directly on TCP.

## 8. Typical HTTP use cases

- Loading web pages and assets.
- Calling REST-style web APIs.
- Uploading and downloading files.
- Submitting forms.
- Retrieving data from backend services.
- Delivering event streams using mechanisms such as Server-Sent Events.

## 9. Common misconceptions

- **HTTP is a programming language.** It is a protocol.
- **HTTP always means plaintext.** HTTPS uses HTTP semantics over TLS-secured communication.
- **HTTP is only for browsers.** Scripts, mobile apps, and services use it too.
- **HTTP is inherently stateful.** The protocol is stateless; applications can add state.
- **HTTP/2 and HTTP/3 are just faster HTTP/1.1 text messages.** They use different framing and transport mechanisms.


## References

- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9112 - HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html)
- [HTTP/2 - RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html)
- [HTTP/3 - RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html)
- [MDN - An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)

---

← Previous [HTTP Fundamentals](../README.md) · Next → [HTTP Request and Response](../02-http-request-response/README.md)
