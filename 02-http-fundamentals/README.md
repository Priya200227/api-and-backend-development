# 02. HTTP Fundamentals

> A practical, standards-aware guide to the protocol that powers communication across the Web.

## Overview

**HTTP (Hypertext Transfer Protocol)** is an application-layer protocol used for communication between clients and servers. It defines how clients express requests for resources or actions and how servers communicate results through responses.

HTTP is not the same as REST, JSON, a browser, or an API. REST is an architectural style; JSON is a data format; browsers and applications are HTTP clients; and an API may use HTTP as its communication protocol.

This section covers HTTP's core model, message structure, methods, status codes, headers, URI components, JSON serialization, cookies, and sessions.

## Learning objectives

After completing this section, you should be able to:

- Explain HTTP's purpose and request–response model.
- Read the structure of HTTP requests and responses.
- Select and reason about HTTP methods, including safety and idempotency.
- Interpret status-code classes and common individual codes.
- Explain the role of request and response headers.
- Parse URLs and distinguish scheme, authority, path, query, and fragment.
- Explain JSON as a data-interchange format and serialization as a process.
- Distinguish cookies from server-side sessions and understand key security attributes.

## Learning path

| # | Topic | Main question |
|---|---|---|
| 01 | [HTTP Overview](01-http-overview/README.md) | What is HTTP, where does it sit, and how has it evolved? |
| 02 | [HTTP Request and Response](02-http-request-response/README.md) | What does an HTTP message contain? |
| 03 | [HTTP Methods](03-http-methods/README.md) | What does a client intend to do with a resource? |
| 04 | [HTTP Status Codes](04-http-status-codes/README.md) | How does a server communicate the outcome? |
| 05 | [HTTP Headers](05-http-headers/README.md) | How is metadata and control information carried? |
| 06 | [URL, URI and Query Parameters](06-url-uri-and-query-parameters/README.md) | How are resources identified and request parameters represented? |
| 07 | [JSON and Serialization](07-json-and-serialization/README.md) | How is structured data represented and transferred? |
| 08 | [Cookies and Sessions](08-cookies-and-sessions/README.md) | How can applications maintain state across HTTP requests? |

## HTTP request–response at a glance

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: HTTP request
    Note over S: Interpret method, target, headers and optional body
    S-->>C: HTTP response
    Note over C: Interpret status, headers and optional body
```

HTTP is stateless at the protocol level: each request can be understood independently. Applications can build stateful experiences using mechanisms such as cookies, session identifiers, authentication tokens, and server-side storage.

## A simplified HTTP message anatomy

```mermaid
flowchart TD
    A[HTTP message] --> B[Start line]
    A --> C[Header fields]
    A --> D[Empty line]
    A --> E[Optional message body]
    B --> F[Request line OR status line]
```

The exact wire format depends on the HTTP version. HTTP/1.1 uses textual start-lines and header fields; HTTP/2 and HTTP/3 use different framing while preserving HTTP semantics.

## Important distinctions

| Do not confuse | Correct distinction |
|---|---|
| HTTP and HTTPS | HTTPS is HTTP communication secured using TLS. |
| HTTP and REST | HTTP is a protocol; REST is an architectural style. |
| Method and endpoint | A method expresses request semantics; a target URI identifies the target resource. |
| Header and body | Headers carry metadata/control fields; a body carries representation or message content when present. |
| URI and query parameter | A URI identifies a resource; the query component is one part of its syntax and may carry parameters. |
| Cookie and session | A cookie is client-side state sent with requests; a session is application-managed state, commonly stored server-side and referenced by a cookie. |
| JSON and serialization | JSON is a text data format; serialization is the process of converting data into a transferable representation. |

## Recommended study workflow

1. Read each chapter and inspect its examples.
2. Reconstruct the diagrams from memory.
3. Use browser developer tools or Postman to inspect real requests and responses.
4. Change one request component at a time and observe the effect.
5. Keep a glossary of terms that are easy to mix up.

## References: primary standards

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9112 — HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html)
- [RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [RFC 3986 — URI Generic Syntax](https://www.rfc-editor.org/rfc/rfc3986.html)
- [RFC 8259 — The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [RFC 6265 — HTTP State Management Mechanism (Cookies)](https://www.rfc-editor.org/rfc/rfc6265.html)
- [MDN — HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)

> **Scope note:** This section introduces HTTP fundamentals. Detailed REST constraints, API resource design, FastAPI routing, validation, dependency injection, and application-specific authentication implementation belong in later chapters.

