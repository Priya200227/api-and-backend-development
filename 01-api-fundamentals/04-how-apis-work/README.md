# 04. How APIs Work

## 1. The big picture

An API call is an interaction in which a consumer uses an exposed contract to request an operation or resource from a provider.

For a typical network API, the interaction follows a request–response pattern:

1. The client prepares a request.
2. The request is transmitted using an agreed protocol.
3. The server receives and interprets it.
4. The server validates and processes it.
5. The server may access data or other services.
6. The server sends a response.
7. The client interprets the result.

The exact steps depend on the API, protocol, infrastructure, and application.

![How API Work](../assets/04-how-api-work.png)

## 2. High-level flow

```mermaid
flowchart TD
    A[Client needs data or an operation] --> B[Construct request]
    B --> C[Send request using protocol]
    C --> D[Server receives request]
    D --> E[Route and validate]
    E --> F[Authenticate / authorize if required]
    F --> G[Execute application logic]
    G --> H[Access database or other services if needed]
    H --> I[Build result or error]
    I --> J[Send response]
    J --> K[Client handles response]
```

## 3. What can a request contain?

For an HTTP API, a request commonly contains:

- **Method:** the intended operation, such as `GET` or `POST`.
- **Target URI:** identifies the resource or operation.
- **Headers:** metadata such as accepted formats or authentication information.
- **Body:** optional content sent with the request, often JSON.

Example:

```http
GET /products/125 HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer <access-token>
```

This is an illustrative HTTP request. The exact headers and authentication scheme depend on the API.

## 4. What happens on the server?

A typical server-side path may include:

| Stage | What may happen |
|---|---|
| Receive | Web server or application server accepts the request. |
| Route | The request is matched to a handler or operation. |
| Validate | Parameters and request data are checked. |
| Authenticate | The caller's identity is established, if required. |
| Authorize | The caller's permission to perform the operation is checked. |
| Execute | Business logic runs. |
| Retrieve / update | Data stores or other services may be accessed. |
| Respond | The server returns a result or an error. |

Not every API uses every stage, and the ordering can vary. For example, authentication may occur in middleware before the request reaches the application handler.

## 5. Example: retrieve a product

A storefront needs product 125.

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

## 6. What happens between client and server?

A network call involves more than invoking a function. Depending on the protocol and deployment, the system may need to:

- Resolve a hostname through DNS.
- Establish a network connection.
- Negotiate transport security, when HTTPS is used.
- Transmit protocol messages.
- Pass through proxies, gateways, load balancers, or middleware.
- Process the request and return data.

These networking details are studied more deeply in HTTP and computer networking topics.

## 7. Important failure points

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

## 8. Retries and duplicate operations

Retries can help with temporary failures, but blindly retrying every operation can create duplicate effects.

For example, retrying a payment request after a timeout may charge twice if the original request succeeded but its response was lost. Systems often use idempotency mechanisms or operation-specific retry rules to address this.

Detailed HTTP method semantics and idempotency are covered in HTTP Fundamentals.

## 9. Quick revision

1. What are the main stages of a typical API call?
2. Why does a server validate incoming data?
3. What is the difference between authentication and authorization?
4. Why can a client experience a timeout even if the server eventually completes the operation?
5. Why can retrying a payment request be dangerous?

## References

- [MDN: HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)
- [MDN: HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Messages)
- [Microsoft: API design guidance](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

## Navigation

[← Previous: Client–Server Architecture](../03-client-server-architecture/README.md) · [API Fundamentals](../README.md) · [Next: API Types →](../05-api-types/README.md)

