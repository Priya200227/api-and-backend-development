# 04. HTTP Status Codes

> [!NOTE]
>
> **Section:** HTTP Status Codes - [By ByteByteGo](https://youtu.be/qmpUfWN7hh4?si=RkJXWjlUAxMV4RzA)
>
> **Purpose:** Understand how HTTP methods express the action a client requests on a resource, compare the semantics of commonly used methods, and learn the important properties of safety and idempotency so that APIs can be designed and called correctly.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## 1. What is an HTTP status code?

An HTTP status code is a three-digit number in a response that communicates the result of the request and the semantics of the response.

Valid HTTP status codes are in the range **100–599**. The first digit identifies the broad class.

## 2. Five status-code classes

| Class | Meaning | General interpretation |
|---|---|---|
| `1xx` | Informational | Request processing continues or protocol information is being communicated. |
| `2xx` | Successful | The request was successfully received, understood, and accepted/fulfilled according to the code. |
| `3xx` | Redirection | Further action is needed to complete the request, commonly another request to a different target. |
| `4xx` | Client error | The request appears to have an error or cannot be fulfilled due to a client-side condition. |
| `5xx` | Server error | The server failed to fulfil an apparently valid request. |

```mermaid
flowchart TD
    A[HTTP response status] --> B[1xx Informational]
    A --> C[2xx Success]
    A --> D[3xx Redirection]
    A --> E[4xx Client error]
    A --> F[5xx Server error]
```

The class provides a general meaning. The specific code provides more detail.

## 3. Common 2xx codes

| Code | Name | Meaning / typical use |
|---|---|---|
| `200` | OK | Request succeeded. |
| `201` | Created | Request succeeded and resulted in one or more resources being created. |
| `202` | Accepted | Request was accepted for processing, but processing is not complete. |
| `204` | No Content | Request succeeded; no response content is sent. |
| `206` | Partial Content | Server is fulfilling a range request with partial representation data. |

A `202 Accepted` response does not guarantee that processing will eventually succeed. The API should provide a way to discover the operation's outcome when necessary.

## 4. Common 3xx codes

| Code | Name | Meaning / typical use |
|---|---|---|
| `301` | Moved Permanently | Target resource has a new permanent URI. |
| `302` | Found | Temporary redirection. |
| `303` | See Other | Client should retrieve another resource, commonly using GET. |
| `304` | Not Modified | A conditional GET or HEAD can use a stored representation. |
| `307` | Temporary Redirect | Temporary redirection; method is not changed by the redirect. |
| `308` | Permanent Redirect | Permanent redirection; method is not changed by the redirect. |

Redirect handling can depend on the client and method. In particular, `307` and `308` preserve the request method.

## 5. Common 4xx codes

| Code | Name | Meaning / typical use |
|---|---|---|
| `400` | Bad Request | Server cannot or will not process the request due to a perceived client error. |
| `401` | Unauthorized | Valid authentication credentials are missing or invalid; an authentication challenge is generally required. |
| `403` | Forbidden | Server understood the request but refuses to fulfil it. |
| `404` | Not Found | No current representation is found for the target resource, or the server is unwilling to disclose that one exists. |
| `405` | Method Not Allowed | Method is known but not supported by the target resource. |
| `409` | Conflict | Request conflicts with the current state of the target resource. |
| `415` | Unsupported Media Type | Content format is not supported for this method/resource. |
| `422` | Unprocessable Content | Content type and syntax are understood, but the instructions cannot be processed. |
| `429` | Too Many Requests | Client sent too many requests in a given amount of time. |

### 401 vs. 403

- `401`: authentication is required or has failed.
- `403`: the server refuses the request, commonly because the caller lacks permission.

Do not interpret `401` as “the user is logged in but lacks access”; that is more commonly represented by `403`.

## 6. Common 5xx codes

| Code | Name | Meaning / typical use |
|---|---|---|
| `500` | Internal Server Error | Unexpected server condition prevented fulfilment. |
| `501` | Not Implemented | Server does not support the functionality required to fulfil the request. |
| `502` | Bad Gateway | Gateway/proxy received an invalid response from an inbound server. |
| `503` | Service Unavailable | Server is currently unable to handle the request, often temporarily. |
| `504` | Gateway Timeout | Gateway/proxy did not receive a timely response from an upstream server. |

## 7. Status code vs. application error

A status code communicates HTTP-level outcome. The response body can provide application-specific detail.

Example:

```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/json

{
  "error": "validation_error",
  "details": [
    {
      "field": "quantity",
      "message": "Must be greater than zero"
    }
  ]
}
```

The exact error schema is defined by the API, not by HTTP itself.

## 8. Status codes and retries

Do not retry every failure automatically.

- A transient `503` or `504` may be retryable, subject to backoff and operation semantics.
- A `400` validation error usually requires changing the request.
- A `401` generally requires obtaining or refreshing credentials.
- A `429` may include `Retry-After`; respect the server's rate-limit guidance.
- Retrying a non-idempotent operation can duplicate effects unless the API provides an idempotency mechanism.

## 9. Common misconceptions

- **All 4xx errors mean the client is at fault.** The class is broad; the specific condition and API context matter.
- **401 means forbidden.** 401 is an authentication challenge/credential issue; 403 is refusal.
- **404 always proves a resource never existed.** It indicates no current representation is found or existence is not disclosed.
- **202 means the work is complete.** It means accepted for processing.
- **500 and 503 are interchangeable.** 500 indicates an unexpected server condition; 503 indicates temporary inability to handle the request.


## References

- [RFC 9110 - Section 15: Status Codes](https://www.rfc-editor.org/rfc/rfc9110.html#section-15)
- [MDN - HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

## Navigation

← Previous: [HTTP Methods](../03-http-methods/README.md) · Nex → [HTTP Headers](../05-http-headers/README.md)
