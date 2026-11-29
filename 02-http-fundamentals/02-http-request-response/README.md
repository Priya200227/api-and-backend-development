# HTTP Request and Response

> [!NOTE]
>
> **Section:** The Life of an HTTP Request - [By Nexus Dots](https://youtu.be/HK3mNoU9WXA?si=de6GLpzYddoaFgcZ)
>
> **Purpose:** Understand the structure of HTTP requests and responses, identify each message component, and trace how a browser request travels through DNS, transport, TLS, server-side processing, and back to the client.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

For a deeper networking-level explanation of request and response structure, refer to the completed Computer Networking notes: [HTTP Request and Response Structure](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/03-http-request-response-structure).

## 1. The message exchange

HTTP communication follows a message exchange: a client sends a **request** and the server returns a corresponding **response**.

The request expresses what the client wants. The response communicates the result and may carry a representation such as JSON, HTML, an image, or other content.

![HTTP request-response sequence](../assets/02-http-request-response/01-request-response-sequence.png)

A response can include an interim response before the final response. For example, `100 Continue` may be sent before the client transmits a large request body. The sequence diagram shows the simplified, common case of one request followed by one final response.

## 2. HTTP request structure (HTTP/1.1)

An HTTP/1.1 request has this general structure:

1. Request line
2. Zero or more header fields
3. Empty line
4. Optional message body

![HTTP request anatomy](../assets/02-http-request-response/02-http-request-anatomy.png)

Example:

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
| Headers | `Host`, `Accept`, `Authorization` | Carry metadata and control information. |
| Empty line | blank line | Separates headers from the optional body. |
| Body | absent here | Optional request content. |

The `Host` field is required in HTTP/1.1 requests. The exact request-target form depends on the request context.

### Request line: method, target, version

The first line in the example is:

```http
GET /products/42?currency=INR HTTP/1.1
```

- `GET` is the method.
- `/products/42?currency=INR` is the request target.
- `HTTP/1.1` identifies the HTTP version in this message syntax.

The method communicates the request's intended semantics; the server decides whether the caller is allowed to perform the operation and how to process it.

### Headers

Headers carry information that helps the server interpret and handle the request.

| Header | Example | Purpose |
|---|---|---|
| `Host` | `api.example.com` | Identifies the target host in HTTP/1.1. |
| `Accept` | `application/json` | Communicates acceptable response media types. |
| `Content-Type` | `application/json` | Describes the media type of the request body, when present. |
| `Authorization` | `Bearer <token>` | Carries credentials for an authentication scheme. |
| `Cookie` | `session_id=...` | Sends matching cookies to the server. |
| `Accept-Encoding` | `gzip, br` | Communicates supported response content codings. |

Do not confuse `Accept` and `Content-Type`: `Accept` is about the response formats the client is willing to receive; `Content-Type` describes the content being sent in the message.

### Empty line and request body

In HTTP/1.1 syntax, an empty line separates the headers from the message body.
A body is optional. For example, a request that submits JSON may look like:

```http
POST /users HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "name": "Priya",
  "role": "Data Analyst"
}
```

A typical `GET` request does not need a body; resource selection is usually expressed through the request target and query parameters. Do not assume every request method must carry a body.

## 3. HTTP response structure (HTTP/1.1)

An HTTP/1.1 response has this general structure:

1. Status line
2. Zero or more header fields
3. Empty line
4. Optional message body

![HTTP response anatomy](../assets/02-http-request-response/03-http-response-anatomy.png)

Example:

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
| Reason phrase | `OK` | Informational text in HTTP/1.1; it is not the source of response semantics. |
| Headers | `Content-Type`, `Cache-Control` | Metadata and response controls. |
| Empty line | blank line | Separates headers from the optional body. |
| Body | JSON object | Optional response content. |

The status code is what clients and intermediaries use for protocol-level interpretation. The reason phrase is explanatory text in HTTP/1.1 and is not authoritative.

### Response body is not guaranteed

A response may have no body. For example:
- A response to `HEAD` has no response content.
- `204 No Content` indicates successful processing with no response content.
- `304 Not Modified` tells a cache-aware client that it can reuse a stored representation; it does not send that representation again.

Do not assume every successful response returns JSON or any body at all.

## 4. Request–response sequence: what happens between client and server?

The exchange itself is only one part of the full journey. The browser may first need to resolve a hostname, establish a transport connection, and secure it with TLS before sending the HTTP request.

![End-to-end HTTP request journey](../assets/02-http-request-response/04-end-to-end-http-request-journey.png)

A typical HTTPS journey can be understood in these stages:

1. **Build the request:** The browser or application constructs the URL, method, headers, and optional body.
2. **Resolve the host:** DNS resolution obtains an IP address when the answer is not already available from a cache or other source.
3. **Establish transport:** The client establishes or reuses a transport connection. HTTP/1.1 and HTTP/2 use TCP; HTTP/3 uses QUIC over UDP.
4. **Secure the connection:** For HTTPS, TLS protects the communication. With HTTP/3, TLS 1.3 is integrated into QUIC.
5. **Send and process HTTP:** The server-side HTTP implementation parses the request, routes it, and invokes the relevant application logic.
6. **Access dependencies if needed:** application logic may read from or update a database, cache, file store, or another service. Not every request requires a database call.
7. **Return and interpret the response:** The server sends a status and headers and may send a body. The client checks the outcome and consumes the response content.

A request does not necessarily map directly to one controller method or one database query. Server frameworks, middleware, reverse proxies, gateways, caches, and service layers may participate.

### How this connects to your Computer Networking notes

You have already studied the lower layers involved in the journey. Revisit these when tracing a request:

| Part of the journey | Networking concept | Your notes |
|---|---|---|
| Hostname resolution | DNS | [DNS](https://github.com/Priya200227/computer-networking/tree/main/04-dns) |
| Transport connection | TCP, UDP, ports, sockets | [Transport Layer](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer) |
| Packet delivery | IP addressing and routing | [IP Addressing & Routing](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing) |
| Local network delivery | Ethernet, Wi-Fi, MAC addresses | [Network Fundamentals](https://github.com/Priya200227/computer-networking/tree/main/01-network-fundamentals) |
| HTTPS protection | TLS | [Security](https://github.com/Priya200227/computer-networking/tree/main/06-security) |
| Traffic intermediaries | Reverse proxies and load balancers | [Application Traffic & Reliability](https://github.com/Priya200227/computer-networking/tree/main/08-application-traffic-and-reliability) |

## 5. Request body vs. response body

- A **request body** carries content sent by the client, such as a JSON document in a `POST` request.
- A **response body** carries content returned by the server, such as a JSON representation.
- Both are optional. Some requests and responses do not carry message content.

| Scenario | Request body | Response body |
|---|---|---|
| Fetch product using `GET` | Commonly absent | Often contains product representation |
| Create product using `POST` | Commonly contains submitted product data | May contain created resource representation |
| `HEAD` request | Usually absent | No response content |
| `204 No Content` response | Depends on request | No response content |
| `304 Not Modified` response | Depends on request | No response content |

The method semantics and status code determine how the message is interpreted. Do not infer body presence from a generic assumption that all requests or responses carry content.

## 6. Content type and representation

The `Content-Type` header describes the media type of the message content.

Examples:

```http
Content-Type: application/json
Content-Type: text/html; charset=utf-8
Content-Type: image/png
```

The `Accept` request header can express which media types the client is willing to receive. This is part of content negotiation.

The body may contain JSON, HTML, image bytes, a PDF, text, or another representation supported by the API.

## 7. Message framing and content length

In HTTP/1.1, message body length is determined according to the message-framing rules, including fields such as `Content-Length` or transfer coding. Incorrect or conflicting framing can create interoperability and request-smuggling risks.

HTTP/2 and HTTP/3 use binary frames and streams; do not apply HTTP/1.1 textual framing assumptions to them.

For an in-depth treatment of request and response structure, header fields, and ETag-based conditional requests, see the linked Computer Networking chapter at the top of this document.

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

## 9. What happens in frontend code?

A browser's `fetch()` API sends a request and resolves with a `Response` object when response headers arrive. The application should inspect the status before consuming the body.

```javascript
const response = await fetch("https://shop.example/products/7", {
  headers: {
    Accept: "application/json"
  }
});

if (!response.ok) {
  throw new Error(`HTTP error: ${response.status}`);
}

const product = await response.json();
console.log(product.name);
```

Important details:

- `fetch()` does not reject just because the server returned `404` or `500`; the code should check `response.ok` or `response.status`.
- A network failure or certain request-level failures can reject the promise.
- `response.json()` reads the response body and parses it as JSON. It is not the same thing as receiving an already-parsed object.
- The body is a stream; it is consumed when a body-reading method such as `json()` is used.

This is browser JavaScript for understanding the client side. The server can be implemented in Python, Java, Go, or another language; HTTP does not require Spring Boot or any specific backend framework.

## 10. Common misconceptions

- **The reason phrase controls the meaning of the response.** The status code carries the protocol semantics; reason phrases are not authoritative.
- **Every request has a body.** Request bodies are optional.
- **Every response has a body.** Some responses have no content.
- **HTTP/2 messages are text formatted like HTTP/1.1.** HTTP/2 uses binary frames.
- **Content-Type and Accept mean the same thing.** Content-Type describes message content; Accept communicates acceptable response media types.
- **Every HTTP request triggers a database query.** A server may respond from a cache, static resource, computed result, or another service.
- **A 404 or 500 automatically makes `fetch()` reject.** The client must check the returned response status.

## References

### Official standards

- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9112 - HTTP/1.1 Message Syntax and Routing](https://www.rfc-editor.org/rfc/rfc9112.html)
- [RFC 9113 - HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html)
- [RFC 9114 - HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)

### Official documentation

- [MDN - HTTP Messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Messages)
- [MDN - Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [MDN - Response](https://developer.mozilla.org/en-US/docs/Web/API/Response)
- [MDN - Request](https://developer.mozilla.org/en-US/docs/Web/API/Request)

---

← Previous [HTTP Overview](../01-http-overview/README.md) · Next → [HTTP Methods](../03-http-methods/README.md)
