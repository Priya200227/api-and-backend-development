# How APIs Work?

> [!NOTE]
>
> **Section:** [How Does It Work?](https://youtu.be/jvycAUm6Dao?si=5ZvSSos8WseqNYRC)
>
> **Purpose:** Understand how an API request is structured, how a client communicates with a server, and how the server returns a result.

[← Back to API Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/01-api-fundamentals)

## The Big Picture

An API call is an interaction in which a consumer uses an exposed contract to request an operation or resource from a provider.

For a typical network API:

1. The client prepares and sends a request.
2. The server receives and processes it.
3. The server may access data or other services.
4. The server returns a response.
5. The client interprets the result.

The exact path depends on the API, protocol, infrastructure, and application.

## What can an HTTP request contain?

An HTTP request commonly contains these components:

- **Method:** the intended operation, such as `GET` or `POST`.
- **Target URI:** identifies the resource or operation.
- **Headers:** metadata such as accepted formats, content type, or authentication information.
- **Body:** optional content sent with the request, often JSON.

![Annotated anatomy of an HTTP request](../assets/http-request-anatomy.png)

The diagram uses a `POST` request so that all four components are visible. The HTTP version is also shown as part of the request line.

Example:

```http
POST /products HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer <access-token>

{
  "name": "Keyboard",
  "price": 2499
}
```

The blank line separates the headers from the body. A body is optional; for example, a `GET` request commonly has no body. The exact headers and authentication scheme depend on the API.

## What happens between client and server?

A network call involves more than invoking a function. For an HTTPS API call, a simplified journey can include:

![Client-server network lifecycle](../assets/client-server-network-lifecycle.png)

1. **DNS lookup:** the hostname is resolved to an IP address, if the result is not already available.
2. **Connection:** the client establishes a transport connection. For HTTPS, TLS is negotiated to protect the communication.
3. **Routing infrastructure:** a proxy, API gateway, or load balancer may route the request. This is deployment-dependent.
4. **Server processing:** the API server routes the request, validates input, checks authentication and authorization when required, and runs application logic.
5. **Data access:** the application may query a database or call another service.
6. **Response:** the server returns an HTTP status, headers, and possibly a response body. The client interprets the result.

> [!IMPORTANT]
> This is a conceptual flow, not a requirement that every request repeats every step. DNS results and network connections can be reused; gateways and database access are not present in every architecture.

## What happens on the server?

A typical server-side path may include:

| Stage | What may happen |
|---|---|
| Receive | A web or application server accepts the request. |
| Route | The request is matched to a handler or operation. |
| Validate | Parameters and request data are checked. |
| Authenticate | The caller's identity is established, if required. |
| Authorize | The caller's permission is checked, if required. |
| Execute | Business logic runs. |
| Retrieve / update | Data stores or other services may be accessed. |
| Respond | The server returns a result or an error. |

Not every API uses every stage, and the ordering can vary. For example, authentication may occur in middleware before the request reaches the application handler.

## Example: retrieve a product

A storefront needs product `125`.

Request:

```http
GET /products/125
Accept: application/json
```

Possible response:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "id": 125,
  "name": "Wireless Keyboard",
  "price": 2499,
  "currency": "INR"
}
```

A possible failure could be:

```http
HTTP/1.1 404 Not Found
Content-Type: application/json
```

```json
{
  "error": "product_not_found",
  "message": "The requested product does not exist."
}
```

The status code and response body communicate whether the operation succeeded or why it failed.

## Important failure points

API calls can fail for multiple reasons:

| Failure | Example |
|---|---|
| Client-side input error | Required field is missing. |
| Authentication failure | Token is absent, invalid, or expired. |
| Authorization failure | Caller lacks permission. |
| Resource failure | Requested record does not exist. |
| Rate limiting | Client exceeds an allowed request rate. |
| Network failure | Connection cannot be established or is interrupted. |
| Timeout | Response does not arrive within the client's time limit. |
| Server failure | Unexpected error occurs during processing. |
| Dependency failure | Database or downstream service is unavailable. |

A client should not assume that every request succeeds. It should handle errors, timeouts, and retry conditions deliberately.

## Retries and duplicate operations

Retries can help with temporary failures, but blindly retrying every operation can create duplicate effects.

For example, retrying a payment request after a timeout may charge twice if the original request succeeded but its response was lost. Systems often use idempotency mechanisms or operation-specific retry rules to address this.

Detailed HTTP method semantics and idempotency are covered in HTTP Fundamentals.

## References

- [MDN: HTTP Request Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)
- [MDN: HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Messages)
- [MDN: HTTP Response Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)

---

← Previous [Client–Server Architecture](../03-client-server-architecture/README.md) · Next → [API Types](../05-api-types/README.md)
