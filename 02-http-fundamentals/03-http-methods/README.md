# 03. HTTP Methods

![HTTP methods diagram](assets/http-methods.svg)
## 1. What is an HTTP method?

An HTTP method indicates the **intended action** to be performed on the target resource. Method semantics are defined by HTTP; they are not merely labels for database CRUD operations.

A method does not by itself reveal exactly what the application will do internally. The server's resource model and API contract determine the application-specific behaviour.

## 2. Common methods

| Method | Core intent | Request content | Safe? | Idempotent? |
|---|---|---:|---:|---:|
| `GET` | Retrieve a representation | Usually none | Yes | Yes |
| `HEAD` | Same as GET, but no response content | Usually none | Yes | Yes |
| `POST` | Ask the target resource to process content according to its own semantics | Common | No | Not inherently |
| `PUT` | Create or replace the target resource's state with the supplied representation | Common | No | Yes |
| `PATCH` | Apply partial modifications to a resource | Common | No | Not inherently |
| `DELETE` | Remove the association between the target resource and its current functionality | Optional / uncommon | No | Yes |
| `OPTIONS` | Discover communication options for a target resource or server | Usually none | Yes | Yes |
| `TRACE` | Diagnostic loop-back of the received request | No | Yes | Yes |
| `CONNECT` | Establish a tunnel to the target server | Depends on use | No | No |

The table summarizes standardized semantics. Whether a server supports a method is a separate question.

## 3. GET

`GET` requests a current representation of the target resource.

```http
GET /products/42 HTTP/1.1
Host: api.example.com
Accept: application/json
```

A `GET` request is defined as safe and idempotent. Safe means the client does not request a state-changing action; it does not mean that logging, metrics, or other incidental server-side effects cannot occur.

## 4. POST

`POST` asks the target resource to process the enclosed representation according to the resource's own semantics.

A common use is creating a subordinate resource:

```http
POST /products HTTP/1.1
Host: api.example.com
Content-Type: application/json

{"name": "Mouse", "price": 999}
```

POST is not inherently idempotent. Repeating a request may create multiple resources or trigger an operation more than once.

## 5. PUT vs. PATCH

### PUT

`PUT` requests that the state of the target resource be created or replaced with the state defined by the request content. It is idempotent by definition.

### PATCH

`PATCH` requests partial modification according to the patch document's semantics. PATCH is not guaranteed to be idempotent; whether a particular patch is idempotent depends on the patch operation and API design.

Example payloads:

```json
// PUT: a complete representation in this illustrative API
{
  "name": "Wireless Mouse",
  "price": 1299,
  "active": true
}
```

```json
// PATCH: a partial change in this illustrative API
{
  "price": 1199
}
```

The exact meaning of PUT and PATCH depends on the target resource and the API's documented representation/patch format.

## 6. Safe vs. idempotent

### Safe

A method is safe when its defined semantics are essentially read-only: the client does not request a state change.

### Idempotent

A method is idempotent when multiple identical requests have the same intended effect on the server as a single request.

Idempotency concerns intended effect, not necessarily identical response bytes or status codes.

Examples:

- Repeating `GET /products/42` should not change the resource.
- Repeating a `PUT` with the same representation should leave the resource in the same intended state.
- Repeating a `DELETE` should have the same intended effect as one DELETE, even if later responses differ (for example, the resource may already be absent).

## 7. CRUD mapping is only a rough guide

| CRUD concept | Common HTTP method | Important qualification |
|---|---|---|
| Read | GET | Retrieves a representation. |
| Create | POST or sometimes PUT | Depends on whether the client or server identifies the target URI. |
| Update | PUT or PATCH | Replacement vs. partial modification semantics matter. |
| Delete | DELETE | Defined semantics are broader than simply running SQL `DELETE`. |

Do not design an API by mechanically translating each SQL operation into an HTTP method. Design around resources and method semantics.

## 8. Method support and Allow

A server can indicate supported methods for a resource using the `Allow` response header, often with `405 Method Not Allowed`.

```http
HTTP/1.1 405 Method Not Allowed
Allow: GET, HEAD
```

## 9. Common misconceptions

- **PUT always means update and POST always means create.** These are common patterns, not the complete standardized definitions.
- **PATCH is always idempotent.** It is not guaranteed to be.
- **GET cannot cause any server-side effect whatsoever.** Incidental effects can occur, but GET's defined semantics must remain safe.
- **Idempotent means the response is identical every time.** It means the intended effect is the same.
- **DELETE must physically erase a database row.** HTTP defines resource semantics, not the provider's storage implementation.

## 10. Quick revision

1. Explain safe and idempotent in your own words.
2. Why is POST not inherently idempotent?
3. What is the semantic difference between PUT and PATCH?
4. Is DELETE idempotent even if the second response differs?
5. Why is CRUD mapping not enough to design an HTTP API?

## References

- [RFC 9110 — Section 9: Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9)
- [MDN — HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)

## Navigation

[← Previous: HTTP Request and Response](../02-http-request-response/README.md) · [HTTP Fundamentals](../README.md) · [Next: HTTP Status Codes →](../04-http-status-codes/README.md)

