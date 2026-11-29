# HTTP Request and Response

> [!NOTE]
>
> **Section:** [HTTP 1 vs HTTP 2 vs HTTP 3](https://youtu.be/UMwQjFzTQXw?si=DH3TQj8jFs9E_bs9)
>
> **Purpose:**

[← Back to HTTP Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## 1. The message exchange

HTTP communication uses messages. A client sends a **request** to a server; the server returns a **response**.

In HTTP/1.1, each message has a start-line, zero or more header fields, an empty line, and an optional message body. HTTP/2 and HTTP/3 use binary framing rather than the HTTP/1.1 textual message syntax.

![HTTP message anatomy diagram](../assets/02-http-request-response.png)

## 2. HTTP request structure (HTTP/1.1)

```http
GET /products/42?currency=INR HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer <token>

```

| Part | Example | Purpose |
|---|---|---|
| Method | `GET` | States the intended operation. |
| Request target | `/products/42?currency=INR` | Identifies the target resource. |
| HTTP version | `HTTP/1.1` | Identifies the protocol version in HTTP/1.1 syntax. |
| Headers | `Host`, `Accept` | Carry metadata and control information. |
| Empty line | blank line | Separates headers from the body. |
| Body | absent here | Optional request content. |

The `Host` field is required in HTTP/1.1 requests. The exact request-target form depends on the request context.

## 3. HTTP response structure (HTTP/1.1)

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: max-age=60

{
  "id": 42,
  "name": "Mechanical Keyboard"
}
```

| Part | Example | Purpose |
|---|---|---|
| HTTP version | `HTTP/1.1` | Protocol version. |
| Status code | `200` | Machine-readable outcome. |
| Reason phrase | `OK` | Informational text in HTTP/1.1; not the source of semantics. |
| Headers | `Content-Type` | Metadata and response controls. |
| Empty line | blank line | Separates headers from body. |
| Body | JSON object | Optional response content. |

## 4. Request–response sequence

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: Request line + headers + optional body
    Note over Server: Parse and process request
    Server-->>Client: Status line + headers + optional body
    Note over Client: Interpret status and response content
```

A single request can be associated with interim responses (such as `100 Continue`) followed by a final response.

## 5. Request body vs. response body

- A request body carries content sent by the client, such as a JSON document in a `POST` request.
- A response body carries content returned by the server, such as a JSON representation.
- Some messages have no body. For example, responses to `HEAD` do not include response content, and `204 No Content` indicates no response content.

Do not assume every `GET` request has a body or that every response contains JSON.

## 6. Content type and representation

The `Content-Type` header describes the media type of the message content.

Examples:

```http
Content-Type: application/json
Content-Type: text/html; charset=utf-8
Content-Type: image/png
```

The `Accept` request header can express which media types the client is willing to receive. This is part of content negotiation.

## 7. Message framing and content length

In HTTP/1.1, message body length is determined according to framing rules, including fields such as `Content-Length` or transfer coding. Incorrect framing can create request-smuggling and interoperability risks.

HTTP/2 and HTTP/3 use their own frame and stream mechanisms; do not apply HTTP/1.1 textual framing assumptions to them.

## 8. Example: creating a resource

Request:

```http
POST /products HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "name": "Mechanical Keyboard",
  "price": 3499
}
```

Possible response:

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /products/43

{
  "id": 43,
  "name": "Mechanical Keyboard",
  "price": 3499
}
```

The example illustrates one possible API contract. A server may choose different response fields or status codes depending on its design and semantics.

## 9. Common misconceptions

- **The reason phrase controls the meaning of the response.** The status code carries the protocol semantics; reason phrases are not authoritative.
- **Every request has a body.** Request bodies are optional.
- **Every response has a body.** Some responses have no content.
- **HTTP/2 messages are text formatted like HTTP/1.1.** HTTP/2 uses binary frames.
- **Content-Type and Accept mean the same thing.** Content-Type describes content being sent; Accept communicates acceptable response media types.

## 10. Quick revision

1. Name the major parts of an HTTP/1.1 request.
2. What separates the header section from the body?
3. What is the role of `Content-Type`?
4. How does `Accept` differ from `Content-Type`?
5. Why should HTTP/1.1 framing rules not be copied directly to HTTP/2?

## References

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9112 — HTTP/1.1 Message Syntax and Routing](https://www.rfc-editor.org/rfc/rfc9112.html)
- [MDN — HTTP Messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Messages)

## Navigation

[← Previous: HTTP Overview](../01-http-overview/README.md) · [HTTP Fundamentals](../README.md) · [Next: HTTP Methods →](../03-http-methods/README.md)

