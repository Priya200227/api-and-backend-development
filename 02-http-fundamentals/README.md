# 02. HTTP Fundamentals

> A practical, standards-aware guide to the protocol that powers communication across the Web.

## Overview

**HTTP (Hypertext Transfer Protocol)** is an application-layer protocol used by clients and servers to exchange requests and responses. It defines the semantics of methods, status codes, fields, and message content that applications use to communicate.

HTTP is not the same as REST, JSON, a browser, or an API. **HTTP** is a communication protocol; **REST** is an architectural style; **JSON** is a data-interchange format; a **browser or application** can act as an HTTP client; and an **API** exposes functionality or data through an interface that may use HTTP.

This section builds from HTTP's request–response model through message structure, methods, status codes, fields, URI components, JSON in HTTP messages, and browser cookies and sessions.

## Learning objectives

After completing this section, you should be able to:

- Explain HTTP's role at the application layer and describe its request–response model.
- Read the important parts of HTTP requests and responses, while recognising that HTTP versions use different wire formats.
- Choose and reason about HTTP methods, including their safety and idempotency properties.
- Interpret status-code classes and common individual status codes.
- Explain how request and response fields carry metadata and control information, including content negotiation, caching, authentication, and cookies.
- Parse a URI and distinguish its scheme, authority, path, query, and fragment components.
- Explain how JSON is carried in HTTP message bodies, how `Content-Type` and `Accept` are used, and how to exchange API JSON using Python.
- Explain how browsers store and return cookies, how server-side sessions maintain application state, and how cookies, sessions, and access tokens differ.
- Recognise important cookie and session security controls and common risks in browser-based authentication.

## Learning path

| # | Topic | Main question |
|---|---|---|
| 01 | [HTTP Overview](01-http-overview/README.md) | What is HTTP, where does it sit, and how has it evolved? |
| 02 | [HTTP Request and Response](02-http-request-response/README.md) | What do HTTP request and response messages contain? |
| 03 | [HTTP Methods](03-http-methods/README.md) | What does a client intend to do with a resource? |
| 04 | [HTTP Status Codes](04-http-status-codes/README.md) | How does a server communicate the outcome of a request? |
| 05 | [HTTP Headers](05-http-headers/README.md) | How do HTTP fields carry metadata and control information? |
| 06 | [URL, URI and Query Parameters](06-url-uri-and-query-parameters/README.md) | How are resources identified and query components represented? |
| 07 | [JSON in HTTP APIs](07-json-in-http-apis/README.md) | How is JSON carried in HTTP messages and described by headers? |
| 08 | [Cookies and Sessions](08-cookies-and-sessions/README.md) | How do cookies and sessions help applications maintain state across requests? |

## HTTP request–response at a glance

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: HTTP request
    Note over S: Interpret method, target, fields and optional content
    S-->>C: HTTP response
    Note over C: Interpret status, fields and optional content
```

HTTP is **stateless at the protocol level**: a request does not automatically inherit application state from an earlier request. Applications can associate requests with a user or workflow using mechanisms such as cookies, session identifiers, access tokens, and server-side storage.

Statelessness does **not** mean that every request needs a new network connection. Connections can be reused, depending on the HTTP version and connection-management behaviour.

## A simplified HTTP message anatomy

The following diagram shows the familiar message layout used by HTTP/1.1:

```mermaid
flowchart TD
    A["HTTP/1.1 message"] --> B["Start line"]
    A --> C["Header fields"]
    A --> D["Empty line"]
    A --> E["Optional message body"]
    B --> F["Request line OR status line"]
```

HTTP/1.1 uses textual start-lines and header fields. HTTP/2 and HTTP/3 use different binary framing, while preserving the core HTTP semantics. Therefore, the diagram is a useful conceptual view of message components, not a literal wire-format diagram for every HTTP version.

## Important distinctions

| Do not confuse | Correct distinction |
|---|---|
| HTTP and HTTPS | HTTPS is HTTP communication protected by TLS. |
| HTTP and REST | HTTP is a protocol; REST is an architectural style. |
| Method and resource | A method expresses request semantics; the request target identifies the target resource. |
| Header fields and message body | Fields carry metadata and control information; message content, when present, carries data such as a representation. |
| URI and query parameter | A URI identifies a resource; the query is one component of URI syntax and may contain application parameters. |
| HTTP and JSON | HTTP defines message exchange; JSON is one possible format for message content. |
| `Content-Type` and `Accept` | `Content-Type` describes the representation being sent; `Accept` communicates which response media types the client can handle. |
| Cookie and session | A cookie is browser-stored data that may be returned with matching requests; a session is application-managed state, commonly stored server-side and referenced by a session identifier. |
| Session and access token | A session commonly refers to server-managed state; an access token is a credential used to access protected resources. They are different concepts and can be used in different architectures. |

## Recommended study workflow

1. Read each chapter and inspect its examples.
2. Reconstruct the diagrams and request flows from memory.
3. Use browser developer tools or Postman to inspect real HTTP requests and responses.
4. Change one request component at a time and observe how the response changes.
5. For cookie behaviour, inspect both `Set-Cookie` responses and later matching `Cookie` requests in the browser's Network and Storage/Application panels.
6. Keep a glossary of terms that are easy to mix up, such as method vs. endpoint, `Content-Type` vs. `Accept`, and cookie vs. session.

## References: standards and documentation

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9112 — HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html)
- [RFC 9113 — HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html)
- [RFC 9114 — HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)
- [RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [RFC 3986 — URI Generic Syntax](https://www.rfc-editor.org/rfc/rfc3986.html)
- [RFC 8259 — The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [RFC 6265 — HTTP State Management Mechanism (Cookies)](https://www.rfc-editor.org/rfc/rfc6265.html)
- [MDN — HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)

> **Scope note:** This section focuses on HTTP concepts and browser-level state mechanisms. Detailed REST constraints and API resource design, FastAPI routing, request validation, dependency injection, and application-specific authentication implementation are covered in later sections.
