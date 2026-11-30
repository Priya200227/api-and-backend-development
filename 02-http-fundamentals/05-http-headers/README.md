# HTTP Headers

> [!NOTE]
>
> **Purpose:** Understand how HTTP header fields carry metadata and control information in requests and responses. Learn how headers describe message content, express client preferences, carry authentication credentials and cookies, control caching, support cross-origin browser requests, improve security, and help trace requests across services.
>
> **Learning focus:** Read the header field, understand which side sends it, identify what behaviour it influences, and know what it does *not* guarantee.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## Learning resources

The videos cover different parts of the topic. Use them in this order rather than treating every video as a separate complete course.

| Resource | Best use in this chapter |
|---|---|
| [HTTP Headers \| HTTP Basics (5/7) — Krishna Iyer](https://youtu.be/BkHfzQhk3MI?si=_KfQGD8Gvhc59-Hj) | Introductory explanation of header fields and examples such as `User-Agent`, `Content-Type`, `Authorization`, `Content-Length`, and `Date`. |
| [HTTP Headers: Real-time Example — Chirag Bhalodia](https://youtu.be/1KGXwxbp7wY?si=v_HPuSwazYu4Rstg) | Visual walkthrough of HTTP/1.1 request and response message structure. Its general/request/response/entity classification is historical; see Section 3 below. |
| [What Are HTTP Headers? — WsCube Cyber Security](https://youtu.be/ySuHRML7fr8?si=mHO7uLzf7cjNlelj) | Header purpose, common fields, connection management, content coding, and security awareness. A few older explanations need the protocol-version clarifications in this README. |
| [HTTP Headers and Cookies — Zach Gollwitzer](https://youtu.be/DxeSGUM16_4?si=Dj67zTyNMMW-pq33) | Browser DevTools, request vs. response headers, `Set-Cookie`, `Cookie`, cookie expiry, and how cookies can carry a session identifier. |
| [HTTP Headers Explained: Data, Auth & Caching — Topictrick](https://youtu.be/ajfBQJ2xp1M?si=U2vUc8a04neGL3v_) | `Content-Type` vs. `Accept`, bearer tokens, `Cache-Control`, ETags, conditional requests, `Location`, custom fields, and correlation IDs. |
| [What Are HTTP Request Headers? — WsCube Cyber Security](https://youtu.be/crn9DxiSVHA?si=PJhBjIKuATCIeMh3) | `Accept`, `Accept-Encoding`, `Authorization`, `Cookie`, `Host`, conditional request fields, `Origin`, `Referer`, and `User-Agent`. |

**Primary application-oriented resource:** Topictrick.  
**Best cookie/session supplement:** Zach Gollwitzer.  
**Best request-header supplement:** WsCube's request-header video.

The videos use some older terminology and simplified explanations. Where they conflict with modern HTTP specifications, this README follows the current standards.

## 1. What are HTTP headers?

HTTP header fields carry **metadata and control information** associated with a request or response. They help the sender and receiver interpret the message and decide how it should be processed.

Examples:

- `Content-Type` describes the media type of message content.
- `Accept` expresses which response media types the client can handle.
- `Authorization` carries credentials for an authentication scheme.
- `Cache-Control` gives caching directives.
- `Set-Cookie` asks a browser to store a cookie.
- `ETag` provides a validator for a selected representation.
- `traceparent` carries distributed-tracing context.

An HTTP field is generally represented as a **field name** and a **field value**. Field names are case-insensitive: `Content-Type` and `content-type` identify the same field. The value syntax and meaning depend on the field definition.

Headers are not usually the main business payload. The body may contain the actual JSON, HTML, image, document, or other representation.

## 2. Where headers appear in an HTTP message

![Where HTTP headers appear](../assets/05-http-headers/01-header-position-in-http-message.svg)

For an HTTP/1.1 message, the simplified layout is:

```http
GET /products/42 HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer <access-token>

```

The blank line separates the header section from an optional message body.

A response follows the same broad layout, but begins with a status line:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: max-age=60
ETag: "product-v7"

{"id": 42, "name": "Keyboard"}
```

A few distinctions matter:

- A request starts with a **request line** in HTTP/1.1.
- A response starts with a **status line** in HTTP/1.1.
- Header fields follow the start line.
- An empty line marks the end of the header section.
- The message body is optional.
- HTTP/2 and HTTP/3 do not send the HTTP/1.1 textual message layout on the wire; they use binary framing and header compression.

## 3. Header categories: old teaching model vs. modern HTTP

The uploaded reference image lists four categories:

1. General headers
2. Request headers
3. Response headers
4. Entity headers

This is a **historical classification** used in older HTTP teaching material. It can help explain the examples in that diagram, but it should not be treated as the current universal classification of HTTP fields.

Modern HTTP specifications define fields according to their individual semantics. In practical work, it is more useful to group fields by purpose, such as:

![HTTP header fields grouped by purpose](../assets/05-http-headers/02-http-header-fields-by-purpose.svg)

- **Request context and preferences:** `Host`, `Accept`, `Accept-Language`, `Origin`.
- **Representation and content:** `Content-Type`, `Content-Encoding`, `Content-Length`.
- **Authentication and state:** `Authorization`, `Cookie`, `Set-Cookie`, `WWW-Authenticate`.
- **Caching and conditional requests:** `Cache-Control`, `ETag`, `If-None-Match`, `Last-Modified`.
- **Browser security and cross-origin behaviour:** `Content-Security-Policy`, `Strict-Transport-Security`, `Access-Control-Allow-Origin`.
- **Routing and observability:** `Host` / `:authority`, `Forwarded`, `traceparent`, `tracestate`.

Some fields are used in requests, some in responses, and some can appear in either direction. For example, `Content-Type` can describe a request body or a response body.

## 4. Request headers

Request headers provide information about the request, the client, its credentials, or its preferences.

| Header | What it communicates | Example |
|---|---|---|
| `Host` | Target host in HTTP/1.1 | `Host: api.example.com` |
| `Accept` | Acceptable response media types | `Accept: application/json` |
| `Accept-Language` | Preferred response languages | `Accept-Language: en` |
| `Accept-Encoding` | Supported response content codings | `Accept-Encoding: gzip, br` |
| `Authorization` | Credentials for an authentication scheme | `Authorization: Bearer <token>` |
| `Cookie` | Cookies applicable to this request | `Cookie: session_id=...` |
| `Content-Type` | Media type of request content, if present | `Content-Type: application/json` |
| `Content-Length` | Message content length when applicable | `Content-Length: 48` |
| `User-Agent` | User-agent software identification | `User-Agent: ExampleClient/1.0` |
| `Origin` | Origin associated with a browser request | `Origin: https://app.example.com` |
| `Referer` | Referring page, when sent under browser policy | `Referer: https://example.com/products` |
| `If-None-Match` | Conditional validator for a stored representation | `If-None-Match: "v7"` |
| `If-Modified-Since` | Date-based conditional validator | `If-Modified-Since: Wed, 21 Oct 2026 07:28:00 GMT` |

**Version note:** `Host` is required in HTTP/1.1 requests. HTTP/2 and HTTP/3 use the `:authority` pseudo-header field to carry the target authority; a `Host` field may also appear under defined rules.

### `Accept` and `Accept-Encoding`

These are preferences sent by the client:

- `Accept` describes the media types the client is willing to receive, such as `application/json`.
- `Accept-Encoding` describes supported content codings, such as `gzip` or `br` (Brotli).

They do not describe what the server actually sent. The response fields `Content-Type` and `Content-Encoding` describe the selected representation and its coding.

### `Authorization`

`Authorization` carries credentials according to an authentication scheme. A common bearer-token example is:

```http
Authorization: Bearer <access-token>
```

The server validates the credential to establish the caller's identity, then checks whether that caller is permitted to perform the requested operation.

The header does **not** grant permission by itself. A valid token may identify a user who still lacks access to a particular resource. Send credentials over HTTPS, keep tokens out of URLs, and redact them from logs and screenshots.

### `Origin`, `Referer`, and `User-Agent`

These fields provide request context, but they are not trustworthy identity proofs.

- `Origin` identifies the origin associated with a browser request and is important to CORS processing.
- `Referer` (the field name uses this historical spelling) may identify the referring page. Browser referrer policies can reduce or omit this information.
- `User-Agent` describes the client software, but the value can be reduced or changed and must not be used as an authentication mechanism.

## 5. Response headers

Response headers provide metadata about the response or instructions that help the client handle it.

| Header | What it communicates | Example |
|---|---|---|
| `Content-Type` | Media type of response content | `Content-Type: application/json` |
| `Content-Encoding` | Coding applied to the representation | `Content-Encoding: gzip` |
| `Content-Length` | Content length when applicable | `Content-Length: 352` |
| `Cache-Control` | Cache freshness and reuse directives | `Cache-Control: max-age=60` |
| `ETag` | Validator for the selected representation | `ETag: "product-v7"` |
| `Last-Modified` | Last-modification timestamp | `Last-Modified: Wed, 21 Oct 2026 07:28:00 GMT` |
| `Location` | Redirect target or created-resource location | `Location: /orders/1001` |
| `Set-Cookie` | Instructs a user agent to store a cookie | `Set-Cookie: session_id=...; Secure; HttpOnly` |
| `WWW-Authenticate` | Authentication challenge, commonly with `401` | `WWW-Authenticate: Bearer` |
| `Retry-After` | Suggested time before retrying | `Retry-After: 120` |
| `Access-Control-Allow-Origin` | Origin allowed to read a CORS response | `Access-Control-Allow-Origin: https://app.example.com` |
| `Strict-Transport-Security` | Browser policy to use HTTPS for a host | `Strict-Transport-Security: max-age=31536000` |
| `Content-Security-Policy` | Browser policy controlling permitted resource sources | `Content-Security-Policy: default-src 'self'` |

The server may also return fields such as `Date`, `Vary`, `Server`, and tracing-related values. Avoid exposing unnecessary server implementation details.

## 6. Content negotiation: `Accept` vs. `Content-Type`

Content negotiation lets a client communicate which representations it can accept. The server chooses an appropriate representation when it supports the requested preferences.

![Content negotiation and content coding](../assets/05-http-headers/03-content-negotiation-and-encoding.svg)

Example request:

```http
GET /reports/7 HTTP/1.1
Host: api.example.com
Accept: application/json
Accept-Language: en
Accept-Encoding: gzip, br
```

Possible response:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Language: en
Content-Encoding: br
Vary: Accept-Encoding

<compressed JSON representation>
```

Understand these pairs:

| Request preference | Response description | Meaning |
|---|---|---|
| `Accept` | `Content-Type` | Media type, such as JSON or HTML |
| `Accept-Language` | `Content-Language` | Natural language of the selected representation |
| `Accept-Encoding` | `Content-Encoding` | Content coding, such as gzip or Brotli |

**Content type is not content encoding.** `application/json` identifies the representation's media type. `br` identifies a compression coding applied to that representation. Content coding is not encryption.

`Vary` tells caches which request fields influenced the selected representation. For example, `Vary: Accept-Encoding` indicates that different content codings may produce different cached variants.

## 7. Authentication and authorization headers

A common API request uses a bearer token:

```http
GET /orders/1001 HTTP/1.1
Host: api.example.com
Authorization: Bearer <access-token>
Accept: application/json
```

The usual sequence is:

1. The client sends credentials in the `Authorization` field.
2. The server validates the credentials or token.
3. The server determines the caller's identity.
4. The server checks the caller's permissions for the requested resource.
5. The server returns the requested representation or an appropriate error.

Authentication and authorization are different:

- **Authentication:** Who is making the request?
- **Authorization:** Is that identity permitted to perform this action?

A `401 Unauthorized` response must include at least one `WWW-Authenticate` challenge. A `403 Forbidden` response means the server refuses to fulfil the request. Detailed status-code semantics are covered in [HTTP Status Codes](../04-http-status-codes/README.md).

## 8. Cookies and server-side sessions

Cookies provide a way for a browser to retain small pieces of state and send them with later matching requests. A common use is carrying an opaque session identifier.

![Cookie and server-side session lifecycle](../assets/05-http-headers/04-cookie-and-session-lifecycle.svg)

### `Set-Cookie`: response from server to browser

After successful sign-in, a server may return:

```http
HTTP/1.1 200 OK
Set-Cookie: __Host-session=<opaque-id>; Path=/; Secure; HttpOnly; SameSite=Lax
```

The browser stores the cookie subject to its attributes and cookie policies.

### `Cookie`: browser to server on a later request

For a subsequent request where the cookie applies, the browser can send:

```http
GET /account HTTP/1.1
Host: app.example.com
Cookie: __Host-session=<opaque-id>
```

The server can use the session identifier to look up server-side session data. The cookie does not itself contain or prove every permission the user has; the server must validate the session and check access on each request.

### Important cookie attributes

| Attribute | Purpose |
|---|---|
| `Secure` | Send the cookie over secure connections (HTTPS), subject to browser rules. |
| `HttpOnly` | Prevent JavaScript from reading the cookie through APIs such as `document.cookie`. |
| `SameSite` | Controls when the cookie is sent with cross-site requests; helps mitigate some CSRF scenarios. |
| `Path` | Limits the request paths for which the browser sends the cookie. |
| `Domain` | Controls which hosts can receive the cookie. Omitting it creates a host-only cookie. |
| `Max-Age` / `Expires` | Controls the cookie lifetime. |

`Path` and `Domain` are scoping controls, not substitutes for server-side authorization. `SameSite` is useful defence-in-depth, not a complete CSRF strategy. Use HTTPS and consider `Secure`, `HttpOnly`, and an appropriate `SameSite` policy for session cookies.

HTTP remains stateless at the protocol level: each request must carry the context needed to process it. Cookies and server-side session stores are application mechanisms that let a website associate separate requests with a continuing user session.

## 9. Caching headers: `Cache-Control`, `ETag`, and conditional requests

Caching can reduce latency, bandwidth use, and repeated server work. HTTP fields describe how a response may be stored, reused, or revalidated.

![ETag conditional cache validation](../assets/05-http-headers/05-etag-conditional-cache-validation.svg)

### `Cache-Control`

Examples:

```http
Cache-Control: max-age=300
Cache-Control: no-cache
Cache-Control: no-store
```

Do not confuse `no-cache` and `no-store`:

- `max-age=300`: a response can be considered fresh for 300 seconds, subject to the other caching rules.
- `no-cache`: a stored response may be kept, but it must be successfully validated before reuse.
- `no-store`: caches are instructed not to store the request or response.

`no-store` is not a complete privacy or security guarantee against a malicious or non-compliant intermediary.

### `ETag` and `If-None-Match`

An ETag is an opaque validator for a selected representation. A server might return:

```http
HTTP/1.1 200 OK
ETag: "product-v7"
Cache-Control: no-cache
Content-Type: application/json
```

Later, the client can revalidate its stored representation:

```http
GET /products/42 HTTP/1.1
If-None-Match: "product-v7"
```

If the selected representation has not changed, the server can return:

```http
HTTP/1.1 304 Not Modified
ETag: "product-v7"
```

A `304` response has no response content; the client reuses its stored representation. If the representation changed, the server returns a new representation, typically with `200 OK` and a new validator.

### `Last-Modified` and `If-Modified-Since`

A server can also provide a modification date:

```http
Last-Modified: Wed, 21 Oct 2026 07:28:00 GMT
```

A client may later send:

```http
If-Modified-Since: Wed, 21 Oct 2026 07:28:00 GMT
```

ETag-based validation is generally more precise than date-only validation. HTTP defines precedence rules when both validators are present.

## 10. Cross-origin requests: `Origin` and CORS response fields

When browser JavaScript requests a resource from a different origin, the browser's same-origin policy restricts what the script can read. Cross-Origin Resource Sharing (CORS) is a mechanism through which a server can state which browser origins may access a response.

![Origin, CORS and authentication](../assets/05-http-headers/06-origin-cors-vs-authentication.svg)

A browser request may include:

```http
Origin: https://app.example.com
```

The server may respond with:

```http
Access-Control-Allow-Origin: https://app.example.com
Vary: Origin
```

For requests involving credentials, the server must use an explicit allowed origin and the appropriate credentials policy; a wildcard origin is not valid for credentialed CORS access.

**Critical distinction:** CORS controls whether browser JavaScript may read a cross-origin response. It is not user authentication and does not replace authorization. Non-browser clients can construct their own `Origin` field, so a server must not treat it as proof that a caller is trusted.

The `Referer` field may provide referring-page context, but it can be omitted or reduced by browser referrer policy. It is also not an authentication factor.

## 11. Connection management and HTTP versions

One of the videos explains `Connection` as though it tells TCP when to establish or terminate a connection. That description is too broad.

- TCP establishes and manages TCP connections.
- HTTP/1.1 uses persistent connections by default, allowing multiple exchanges to reuse a connection.
- In HTTP/1.1, `Connection: close` indicates that the sender intends to close the connection after the current response.
- `Connection` is a hop-by-hop field. It is not a general end-to-end instruction.
- HTTP/2 and HTTP/3 prohibit connection-specific fields such as `Connection`, `Keep-Alive`, `Proxy-Connection`, `Transfer-Encoding`, and `Upgrade` (with a narrow `TE: trailers` exception).

![Connection-related fields across HTTP versions](../assets/05-http-headers/07-http-header-fields-by-version.svg)

### `Content-Length` vs. `Transfer-Encoding`

These are not interchangeable:

- `Content-Length` communicates the content length in octets when applicable.
- `Transfer-Encoding` in HTTP/1.1 describes a transfer coding used for message transfer, such as `chunked`.
- Chunked transfer coding is **not** IP packet fragmentation and is not the same as content compression.
- HTTP/2 and HTTP/3 use their own frame and stream mechanisms; HTTP/1.1 chunked transfer coding is not used there.

For a deeper networking explanation, see:
- [HTTP/1.1 connection reuse and head-of-line blocking](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/04-http1.1-connection-reuse-and-blocking)
- [HPACK — HTTP/2 header compression](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/07-hpack-header-compression)

## 12. Security response headers

Some response headers instruct browsers to apply additional security restrictions. Examples include:

| Header | Typical purpose |
|---|---|
| `Strict-Transport-Security` | Tells a browser to use HTTPS for the host for a specified period. |
| `Content-Security-Policy` | Restricts which sources a browser may load or execute. |
| `X-Content-Type-Options: nosniff` | Prevents certain MIME-type sniffing behaviours. |
| `Referrer-Policy` | Controls how much referrer information is sent. |
| `Permissions-Policy` | Controls access to selected browser features. |

These fields are especially relevant to browser-rendered web applications. Not every field applies to every JSON API response.

Security headers are defence-in-depth. They do not replace secure coding, input validation, authentication, authorization, HTTPS, or correct session management.

## 13. Custom headers and tracing across services

Applications sometimes need to exchange additional metadata. Before defining a custom field, check whether a standardized field already exists. Custom names do not need an `X-` prefix; that convention is historical.

For distributed tracing, the W3C Trace Context standard defines:

- `traceparent`: carries the trace ID, parent ID, and trace flags.
- `tracestate`: carries additional vendor-specific tracing context.

![Distributed tracing with traceparent](../assets/05-http-headers/08-distributed-tracing-traceparent.svg)

A custom field such as `X-Correlation-ID` may also be used by an organization, but its format and behaviour must be documented. Do not put secrets or personal data in tracing fields, and validate or replace untrusted incoming identifiers according to the system's trust boundary.

## 14. Practical example: several headers working together

A product API request could look like this:

```http
GET /products/42 HTTP/1.1
Host: api.example.com
Accept: application/json
Accept-Language: en
Accept-Encoding: gzip, br
Authorization: Bearer <access-token>
If-None-Match: "product-v7"
traceparent: 00-<trace-id>-<parent-id>-01
```

Each field has a separate responsibility:

- `Host` identifies the HTTP/1.1 target host.
- `Accept` expresses the preferred response media type.
- `Accept-Language` expresses a language preference.
- `Accept-Encoding` lists supported content codings.
- `Authorization` carries credentials.
- `If-None-Match` asks the server to validate a stored representation.
- `traceparent` propagates tracing context.

A possible response when the representation is unchanged:

```http
HTTP/1.1 304 Not Modified
ETag: "product-v7"
Cache-Control: no-cache
Vary: Accept-Encoding
traceparent: 00-<trace-id>-<server-span-id>-01
```

The client can reuse its stored representation. If the resource changed, the server would return the updated representation instead.

## 15. Inspecting headers in practice

### Browser Developer Tools

1. Open a page in Chrome or another browser.
2. Open **Developer Tools → Network**.
3. Reload the page or perform an API action.
4. Select the request.
5. Inspect **General**, **Request Headers**, **Response Headers**, and **Payload**.
6. Compare `Accept` in the request with `Content-Type` in the response.
7. Inspect `Set-Cookie` and later `Cookie` behaviour where applicable.

### Python example

You can inspect response headers from Python without using Java or Spring Boot:

```python
import requests

url = "https://api.example.com/products/42"

response = requests.get(
    url,
    headers={
        "Accept": "application/json",
        "Accept-Language": "en",
    },
    timeout=10,
)

print("Status:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))
print("Cache-Control:", response.headers.get("Cache-Control"))
print("ETag:", response.headers.get("ETag"))
```

Use a real API endpoint for practice. Do not hard-code production credentials or paste access tokens into public repositories.

## 16. Common misconceptions

- **“General, request, response, and entity headers are the four current universal groups.”** This is an older teaching classification, not the modern universal model.
- **“Content-Type and Accept mean the same thing.”** `Accept` is a request preference; `Content-Type` describes the content actually sent.
- **“Content-Encoding is encryption.”** It identifies a representation coding such as compression, not confidentiality protection.
- **“Transfer-Encoding: chunked is packet fragmentation.”** It is HTTP/1.1 message framing, not TCP/IP packet fragmentation.
- **“Connection controls the TCP handshake.”** TCP manages transport connections; HTTP/1.1 `Connection` expresses hop-by-hop HTTP connection behaviour.
- **“Connection: keep-alive is how HTTP/2 and HTTP/3 keep connections open.”** HTTP/2 and HTTP/3 do not use connection-specific fields such as `Connection`.
- **“Authorization means the server automatically grants permission.”** The server must validate credentials and separately check permissions.
- **“Origin proves the requester is trusted.”** It is request context used by browser security mechanisms, not an identity credential.
- **“A cookie is the server-side session itself.”** A cookie may carry a session identifier; the session data may live on the server.
- **“no-cache means do not store.”** `no-cache` means validate before reuse; `no-store` instructs caches not to store.
- **“Every custom header must start with X-.”** That is not a current requirement.

## References

### Official HTTP specifications

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [RFC 9112 — HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html)
- [RFC 9113 — HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html)
- [RFC 9114 — HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)
- [RFC 10025 — Cookies: HTTP State Management Mechanism (July 2026; obsoletes RFC 6265)](https://auth48-transition.rfc-editor.org/authors/rfc10025.html)

### Official standards and security guidance

- [W3C — Trace Context](https://www.w3.org/TR/trace-context/)
- [IANA — HTTP Field Name Registry](https://www.iana.org/assignments/http-fields/http-fields.xhtml)
- [OWASP — HTTP Security Response Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)

### Technical references

- [MDN — HTTP Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [MDN — Content negotiation](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Content_negotiation)
- [MDN — HTTP Cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies)
- [MDN — Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)

### Related Computer Networking notes

These chapters provide deeper networking context for concepts introduced here:

- [HTTP Request and Response Structure](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/03-http-request-response-structure)
- [HTTP/1.1 Connection Reuse and Blocking](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/04-http1.1-connection-reuse-and-blocking)
- [HPACK — HTTP/2 Header Compression](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/07-hpack-header-compression)

---

← Previous [HTTP Status Codes](../04-http-status-codes/README.md) · Next → [URL, URI and Query Parameters](../06-url-uri-and-query-parameters/README.md)
