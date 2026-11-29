# 05. HTTP Headers

![HTTP header groups diagram](assets/http-header-groups.svg)
## 1. What are HTTP headers?

HTTP header fields carry metadata and control information associated with a request or response. They can describe content, express preferences, carry credentials, influence caching, identify intermediaries, and support connection management.

A header field is generally represented as a field name and field value. Field names are case-insensitive.

## 2. Where headers appear

```mermaid
flowchart TD
    A[HTTP message] --> B[Start line]
    A --> C[Header section]
    A --> D[Empty line]
    A --> E[Optional body]
    C --> F[Content-Type]
    C --> G[Authorization]
    C --> H[Cache-Control]
```

Headers appear after the start line and before the empty line that separates them from any message body.

## 3. Request headers

Request headers provide information about the request or client preferences.

| Header | Purpose | Example |
|---|---|---|
| `Host` | Identifies the target host in HTTP/1.1 | `Host: api.example.com` |
| `Accept` | Lists acceptable response media types | `Accept: application/json` |
| `Authorization` | Carries credentials for an authentication scheme | `Authorization: Bearer <token>` |
| `Content-Type` | Describes the media type of request content | `Content-Type: application/json` |
| `User-Agent` | Identifies the user-agent software | `User-Agent: ExampleClient/1.0` |
| `Accept-Language` | Expresses language preferences | `Accept-Language: en` |
| `If-None-Match` | Makes a conditional request using an entity tag | `If-None-Match: "abc123"` |

## 4. Response headers

Response headers provide metadata about the response or instructions for handling it.

| Header | Purpose | Example |
|---|---|---|
| `Content-Type` | Describes response content | `Content-Type: application/json` |
| `Cache-Control` | Directives for caches | `Cache-Control: max-age=60` |
| `ETag` | Validator for a selected representation | `ETag: "abc123"` |
| `Location` | Identifies a related or newly created resource, or redirect target | `Location: /products/43` |
| `Set-Cookie` | Instructs a user agent to store a cookie | `Set-Cookie: session=...; HttpOnly` |
| `Retry-After` | Indicates when a follow-up request may be made | `Retry-After: 120` |
| `WWW-Authenticate` | Provides an authentication challenge | `WWW-Authenticate: Bearer` |

## 5. Content negotiation

A client can express preferences using request headers such as `Accept`, `Accept-Language`, and `Accept-Encoding`. The server selects an appropriate representation when it supports the requested options.

Example:

```http
GET /reports/7 HTTP/1.1
Host: api.example.com
Accept: application/json
Accept-Language: en
```

The response may describe the chosen representation:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Language: en
```

## 6. Authentication headers

The `Authorization` header carries credentials according to an authentication scheme.

Example:

```http
Authorization: Bearer eyJ...
```

Do not place secrets in URLs or log sensitive authorization values. HTTPS is essential for protecting credentials in transit.

## 7. Caching headers

Caching headers help clients and intermediaries decide whether a stored response can be reused or must be revalidated.

Examples:

```http
Cache-Control: max-age=300
ETag: "version-17"
```

A client can later send a conditional request:

```http
If-None-Match: "version-17"
```

If the representation has not changed, the server can respond with `304 Not Modified`, allowing the client to reuse its stored representation.

Caching rules are more nuanced than simply setting `max-age`; directives, authorization, validators, shared/private caches, and method/status semantics matter.

## 8. Custom headers

Applications sometimes define extension fields, but should avoid inventing headers when a standard field already exists. Field names beginning with `X-` are not required for custom fields; the historical `X-` convention is deprecated as a general naming recommendation.

Document custom fields clearly and define their behaviour, allowed values, and compatibility expectations.

## 9. Common misconceptions

- **Headers are the same as query parameters.** Headers carry message metadata/control information; query parameters are part of the target URI.
- **Content-Type and Accept are interchangeable.** Content-Type describes the content being sent; Accept expresses acceptable response media types.
- **Header names are case-sensitive.** HTTP field names are case-insensitive.
- **Authorization headers make a request secure by themselves.** Transport security and correct authentication/authorization handling are still required.
- **Every custom header should start with X-.** That is not a current requirement or general best practice.

## 10. Quick revision

1. What information do HTTP headers carry?
2. Compare Accept and Content-Type.
3. What is the purpose of ETag and If-None-Match?
4. What is the role of Set-Cookie?
5. Why should authorization credentials not be placed in a URL?

## References

- [RFC 9110 — HTTP Semantics, Field Definitions](https://www.rfc-editor.org/rfc/rfc9110.html#section-6)
- [RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [MDN — HTTP Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers)

## Navigation

[← Previous: HTTP Status Codes](../04-http-status-codes/README.md) · [HTTP Fundamentals](../README.md) · [Next: URL, URI and Query Parameters →](../06-url-uri-and-query-parameters/README.md)

