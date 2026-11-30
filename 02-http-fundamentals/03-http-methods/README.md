# HTTP Methods

> [!NOTE]
>
> **Section:** HTTP Methods — [Postman Tutorial](https://youtu.be/geGsavlMVDQ?si=M5dpt3u4so8v8GuT)
>
> **Purpose:** Understand how HTTP methods express the action a client requests on a resource, compare the semantics of commonly used methods, and learn the important properties of safety and idempotency so that APIs can be designed and called correctly.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## 1. What is an HTTP method?

An **HTTP method** indicates the intended action to be performed on the target resource.

For example, a client may ask the server to:
- Retrieve a representation.
- Submit content for processing.
- Replace or partially modify a resource.
- Remove a resource's current representations.
- Discover communication options or establish a tunnel.

HTTP defines method semantics. They are not simply labels for database CRUD operations. A method doesn't reveal exactly what the application does internally; the server's resource model and API contract determine the application-specific behaviour.

HTTP method names are case-sensitive tokens. Standardized methods are conventionally written in uppercase.

## 2. Common HTTP methods

![HTTP methods overview](../assets/03-http-methods/01-http-methods-overview.png)

| Method | Standardized intent | Safe? | Idempotent? | Common use |
|---|---|---:|---:|---|
| `GET` | Transfer a current representation of the target resource. | Yes | Yes | Retrieve a product, user, or report. |
| `HEAD` | Same as `GET`, but do not transfer response content. | Yes | Yes | Check metadata such as content type or length. |
| `POST` | Perform resource-specific processing on the request content. | No | No, not inherently | Submit a form or create a subordinate resource. |
| `PUT` | Create or replace the target resource's state with the request content. | No | Yes | Replace a known resource representation. |
| `PATCH` | Apply partial modifications described by a patch document. | No | Not guaranteed | Change selected fields of a resource. |
| `DELETE` | Remove the target resource's current representations. | No | Yes | Delete or deactivate a resource according to the API contract. |
| `OPTIONS` | Describe communication options for the target resource. | Yes | Yes | Discover supported methods; browser CORS preflight. |
| `TRACE` | Perform a message loop-back diagnostic test. | Yes | Yes | Diagnostic use; often disabled for security reasons. |
| `CONNECT` | Establish a tunnel to the server identified by the target resource. | No | No | HTTPS tunnelling through an HTTP proxy. |

The table summarizes standardized semantics in RFC 9110. It does not mean every server implements every method. General-purpose HTTP servers are required to support `GET` and `HEAD`; other methods are optional.

## 3. GET and HEAD — retrieve a representation or its metadata

### GET

`GET` asks for a current representation of the target resource.

```http
GET /products/42 HTTP/1.1
Host: api.example.com
Accept: application/json
```

A possible response:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": 42,
  "name": "Wireless Mouse",
  "price": 999
}
```

`GET` is **safe** and **idempotent**:
- Safe: the client is asking to retrieve information, not to change the resource.
- Idempotent: repeating the same request has the same intended effect as sending it once.

A server may still record access logs, update metrics, or perform other incidental operations. Those effects do not change the safe semantics of `GET`.

### HEAD

`HEAD` is like `GET`, but the server does not send response content.

```http
HEAD /products/42 HTTP/1.1
Host: api.example.com
```

A response may look like:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 68
Last-Modified: Tue, 24 Nov 2026 10:30:00 GMT
```

The response headers should describe what would have been sent for the corresponding `GET`, subject to the rules for `HEAD`. `HEAD` can be useful when a client needs metadata without downloading the representation.

## 4. POST — ask a resource to process content

`POST` asks the target resource to process the enclosed content according to that resource's own semantics. A common API pattern is to send a new item to a collection endpoint so the server can create a resource and assign its identifier.

```http
POST /products HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "name": "Wireless Mouse",
  "price": 999
}
```

A possible response:

```http
HTTP/1.1 201 Created
Location: /products/43
Content-Type: application/json

{
  "id": 43,
  "name": "Wireless Mouse",
  "price": 999
}
```

`POST` is **not inherently idempotent**. Repeating a request can create multiple resources or trigger an operation more than once.

For example, retrying an order-creation request after a timeout may create a second order if the first request succeeded but its response was lost. APIs that need safe retries may define an application-level idempotency-key mechanism. That mechanism is an API design feature, not a property automatically provided by `POST`.

## 5. PUT vs. PATCH — replacement vs. partial modification

These methods are both used to modify resources, but they describe different intentions.

![PUT versus PATCH](../assets/03-http-methods/02-put-vs-patch.png)

### PUT: replace the target resource state

`PUT` asks the server to create or replace the state of the target resource with the state defined by the request content.

```http
PUT /products/42 HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
  "name": "Wireless Mouse",
  "price": 1299,
  "active": true
}
```

In this illustrative API, the client sends the complete intended representation. Fields omitted from a replacement representation are not automatically preserved; exact representation and validation rules are defined by the API.

`PUT` is **idempotent by definition**. Sending the same replacement request repeatedly should leave the target resource in the same intended state as sending it once.

The response can differ between attempts. For example, the first request might create the resource and return `201 Created`, while a later identical request might return `200 OK` or `204 No Content`.

### PATCH: apply partial modifications

`PATCH` asks the server to apply a patch document to the current resource.

```http
PATCH /products/42 HTTP/1.1
Host: api.example.com
Content-Type: application/merge-patch+json

{
  "price": 1199
}
```

In this example, only the price is being changed. The name and active fields remain as they were.

PATCH does not have one universal body format. The `Content-Type` identifies the patch format, for example:
- `application/merge-patch+json` — JSON Merge Patch.
- `application/json-patch+json` — JSON Patch, a sequence of operations such as `add`, `remove`, and `replace`.

PATCH is **not guaranteed to be idempotent**. Whether a particular patch is idempotent depends on the patch instructions and the API design. For example, setting a field to a fixed value can be idempotent; an operation that increments a number is not.

When concurrent updates matter, a client can use a conditional request such as `If-Match` with an ETag so the patch is applied only if the resource has not changed since the client last retrieved it.

## 6. DELETE — remove a resource's current representations

`DELETE` asks the server to remove the association between the target resource and its current functionality. It does not require the server to physically erase a database row or permanently destroy every trace of the data.

```http
DELETE /products/42 HTTP/1.1
Host: api.example.com
```

A server may implement deletion as:
- Physical deletion.
- Soft deletion or archival.
- Marking a resource as inactive.
- Removing a relationship or association.

The actual storage behaviour is an implementation detail governed by the API contract.

`DELETE` is **idempotent** in terms of intended effect. Repeating the request should leave the resource in the same intended state as sending it once. The responses need not be identical: the first may return `204 No Content`, while a later request may return `404 Not Found`.

## 7. Safe vs. idempotent

These properties are related, but they do not mean the same thing.

![Safe and idempotent methods matrix](../assets/03-http-methods/03-safe-vs-idempotent.png)

### Safe

A method is **safe** when its defined semantics are essentially read-only: the client does not request, and does not expect, a change to the target resource.

Standardized safe methods:
- `GET`
- `HEAD`
- `OPTIONS`
- `TRACE`

Safe does not mean that the server performs absolutely no side effects. Access logs, metrics, and other incidental operations may still occur. The important point is that the client did not request a state-changing action.

### Idempotent

A method is **idempotent** when multiple identical requests have the same intended effect on the server as a single request.

Standardized idempotent methods:
- All safe methods: `GET`, `HEAD`, `OPTIONS`, `TRACE`.
- `PUT`.
- `DELETE`.

Idempotency is about the **intended effect**, not identical response bytes, status codes, logs, or audit records.

### Why does idempotency matter?

Imagine a client sends a `PUT` request but the connection drops before the response arrives. The client may not know whether the server applied the request.

Because `PUT` is idempotent, repeating the same request has the same intended effect as the original request. This makes automatic retry strategies safer for idempotent methods, although clients must still consider application-specific conditions and concurrency.

Do not automatically retry a non-idempotent operation such as a typical `POST` unless the API provides a reliable mechanism to determine whether the original operation was applied or to prevent duplicate effects.

## 8. CRUD mapping is only a rough guide

CRUD is a useful way to think about data operations, but HTTP methods are not defined as direct aliases for SQL statements.

| CRUD concept | Common HTTP method | Important qualification |
|---|---|---|
| Create | `POST` or sometimes `PUT` | `POST` is common when the server assigns the new resource URI; `PUT` can create when the client targets a known URI. |
| Read | `GET` | Retrieves a representation; `HEAD` retrieves metadata without response content. |
| Update | `PUT` or `PATCH` | `PUT` replaces target state; `PATCH` applies partial modifications. |
| Delete | `DELETE` | HTTP defines resource semantics, not whether the server runs SQL `DELETE`. |

Do not design an API by mechanically translating each SQL operation into an HTTP method. Design around resources and method semantics.

## 9. OPTIONS, TRACE, CONNECT and method support

### OPTIONS

`OPTIONS` asks the server to describe communication options for the target resource.

A response may include an `Allow` header:

```http
OPTIONS /products/42 HTTP/1.1
Host: api.example.com
```

```http
HTTP/1.1 204 No Content
Allow: GET, HEAD, PUT, PATCH, DELETE, OPTIONS
```

Browsers also use `OPTIONS` for CORS preflight requests in cross-origin scenarios. CORS preflight is a specific browser use of `OPTIONS`, not the complete definition of the method.

### TRACE

`TRACE` performs a diagnostic loop-back test: the server reflects the received request message in the response, subject to protocol rules. It is rarely needed by ordinary application clients and is often disabled because reflecting request data can expose sensitive information.

### CONNECT

`CONNECT` asks a proxy to establish a tunnel to the target server. A common use is creating a tunnel through an HTTP proxy before TLS communication with an HTTPS website.

### Allow, 405 and 501

The `Allow` response header lists the methods currently supported by a target resource. The list can differ by resource and can change over time.

If a recognized method is not allowed for a target resource, the server responds with `405 Method Not Allowed`. RFC 9110 requires a 405 response to include an `Allow` header listing the methods currently supported by that resource.

```http
HTTP/1.1 405 Method Not Allowed
Allow: GET, HEAD
```

If the server does not recognize the method or does not implement it, RFC 9110 says the origin server should respond with `501 Not Implemented`.

![Method selection and Allow](../assets/03-http-methods/04-method-selection-and-allow.png)

## 10. Common misconceptions

- **PUT always means update and POST always means create.** These are common API patterns, not the complete standardized definitions.
- **PATCH is always idempotent.** PATCH is not guaranteed to be idempotent, though a particular patch operation can be.
- **Safe means the server has no side effects at all.** It means the client did not request a state-changing action.
- **GET must not produce any incidental server-side activity.** Logging and metrics can still occur; GET's defined semantics must remain safe.
- **Idempotent means the response is identical every time.** It means the intended effect is the same.
- **DELETE must physically erase a database row.** HTTP defines resource semantics, not the provider's storage implementation.
- **OPTIONS is only for CORS.** CORS preflight is one use of OPTIONS; the method has broader protocol semantics.
- **Every server supports every HTTP method.** Method support is implementation- and resource-dependent.

## References

### Official standards

- [RFC 9110 — HTTP Semantics, Section 9: Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9)
- [RFC 5789 — PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html)
- [RFC 6902 — JavaScript Object Notation (JSON) Patch](https://www.rfc-editor.org/rfc/rfc6902.html)
- [RFC 7396 — JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396.html)

### Official documentation

- [MDN — HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)

---

← Previous [HTTP Request and Response](../02-http-request-response/README.md) · Next → [HTTP Status Codes](../04-http-status-codes/README.md)
