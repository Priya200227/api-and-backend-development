# HTTP Status Codes

> [!NOTE]
>
> **Section:** HTTP Status Codes - [ByteByteGo](https://youtu.be/qmpUfWN7hh4?si=RkJXWjlUAxMV4RzA)
>
> **Purpose:** Understand how an HTTP response communicates the outcome of a request, learn the five status-code classes, interpret commonly used codes, and decide how clients should handle errors, redirections, and retries.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## 1. What is an HTTP status code?

An **HTTP status code** is a three-digit number in a response that communicates the result of the request and contributes to the semantics of the response, including whether the request succeeded and whether response content is included.

Valid HTTP status codes range from **100 to 599**. The first digit identifies the broad response class; the last two digits identify a more specific status within that class.

![HTTP status code classes](../assets/04-http-status-codes/01-status-code-classes.png)

The client is expected to understand the general class even if it does not recognize a particular status code. For example, an unknown `471` code is treated as belonging to the `4xx` client-error class.

## 2. The five status-code classes

| Class | Name | General meaning |
|---|---|---|
| `1xx` | Informational | The request was received; processing continues or protocol information is being communicated. |
| `2xx` | Successful | The request was successfully received, understood, and accepted or fulfilled according to the specific code. |
| `3xx` | Redirection | Further action may be needed to complete the request, commonly involving another request or a cached representation. |
| `4xx` | Client error | The request appears to contain an error or cannot be fulfilled because of a client-side condition. |
| `5xx` | Server error | The server failed to fulfil an apparently valid request. |

**Remember:** The class provides the broad meaning. The specific status code provides the detail.

![Common status codes](../assets/04-http-status-codes/02-common-status-codes.png)

## 3. Common 1xx - Informational

A `1xx` response is an **interim response**. It communicates progress or protocol information before the final response.

| Code | Name | Meaning / typical use |
|---|---|---|
| `100` | Continue | The client may continue sending the request, commonly after an `Expect: 100-continue` header. |
| `101` | Switching Protocols | The server is switching protocols as requested by the client. |
| `103` | Early Hints | The server sends preliminary response information, often to help the client prepare to load resources. |

A `1xx` response is not the final outcome of the request. A client should continue to handle the exchange until it receives the final response.

## 4. Common 2xx - Successful

A `2xx` code indicates success, but the exact meaning differs by code.

| Code | Name | Meaning / typical use |
|---|---|---|
| `200` | OK | The request succeeded. The response content depends on the method and API. |
| `201` | Created | The request succeeded and created one or more resources. A `Location` header can identify the created resource. |
| `202` | Accepted | The request was accepted for processing, but processing has not necessarily completed. |
| `204` | No Content | The request succeeded; the response has no content. |
| `206` | Partial Content | The server is returning a requested range of a representation. |

### Important: 200 vs. 201 vs. 202 vs. 204

- **200 OK:** The operation succeeded and a response representation is commonly returned.
- **201 Created:** A resource was created as a result of the request.
- **202 Accepted:** The server accepted the request for processing. This does **not** guarantee that the work will eventually succeed or is already complete.
- **204 No Content:** The operation succeeded, but there is no response content.

For a long-running task, an API may return `202 Accepted` with an operation or status URL that the client can poll. That follow-up mechanism is an application/API design choice; HTTP does not automatically send a later completion response for the original request.

## 5. Common 3xx - Redirection

A `3xx` response indicates that additional action may be needed to complete the request. The `Location` header commonly identifies the next URI.

| Code | Name | Meaning / typical use |
|---|---|---|
| `301` | Moved Permanently | The target resource has a new permanent URI. |
| `302` | Found | The target is temporarily available at another URI. |
| `303` | See Other | The client is directed to retrieve another resource, commonly using `GET`. |
| `304` | Not Modified | A conditional `GET` or `HEAD` can reuse a stored representation. |
| `307` | Temporary Redirect | Temporary redirection; the request method is preserved. |
| `308` | Permanent Redirect | Permanent redirection; the request method is preserved. |

### 301 / 302 vs. 307 / 308

The important distinction is whether the request method is preserved:

- `307` and `308` explicitly preserve the method and request content when the client follows the redirect.
- `301` and `302` have historical user-agent behaviour where a `POST` can be changed to `GET`.
- `303` directs the client to retrieve the indicated resource, normally with `GET` (or `HEAD` where applicable).

### What does 304 Not Modified mean?

`304` is associated with conditional requests and caching. A client may send a validator such as `If-None-Match` with an ETag. If the representation has not changed, the server can respond with `304 Not Modified`, allowing the client to reuse its stored representation rather than downloading it again.

## 6. Common 4xx - Client errors

A `4xx` response indicates that the server believes the request cannot be fulfilled because of a client-side condition. The exact cause depends on the status code.

| Code | Name | Meaning / typical use |
|---|---|---|
| `400` | Bad Request | Malformed syntax, invalid request framing, or another perceived client error. |
| `401` | Unauthorized | Valid authentication credentials are missing or invalid. The response must include a `WWW-Authenticate` challenge. |
| `403` | Forbidden | The server understood the request but refuses to fulfil it. |
| `404` | Not Found | No current representation is found, or the server is unwilling to disclose that one exists. |
| `405` | Method Not Allowed | The method is known but not allowed for the target resource. The response must include `Allow`. |
| `409` | Conflict | The request conflicts with the current state of the target resource. |
| `415` | Unsupported Media Type | The request content format is not supported for the method or target resource. |
| `422` | Unprocessable Content | The content type and syntax are understood, but the contained instructions cannot be processed. |
| `429` | Too Many Requests | The client has sent too many requests in a given amount of time. |

### 401 vs. 403

These are commonly confused:

| `401 Unauthorized` | `403 Forbidden` |
|---|---|
| The request lacks valid authentication credentials. | The server refuses to fulfil the request. |
| The client may need to authenticate or provide valid credentials. | Re-authenticating with the same identity may not solve the problem. |
| The response must include `WWW-Authenticate`. | A challenge is not required by the definition of 403. |

A practical rule: `401` is about authentication credentials; `403` is a refusal to grant the requested access or perform the request.

### 404 does not always mean the resource never existed

A `404 Not Found` response means that the server did not find a current representation for the target resource, or is unwilling to disclose that one exists. APIs may intentionally use `404` to avoid revealing the existence of protected resources.

## 7. Common 5xx - Server errors

A `5xx` response means the server failed to fulfil an apparently valid request. It may be the origin server or an intermediary such as a gateway or proxy.

| Code | Name | Meaning / typical use |
|---|---|---|
| `500` | Internal Server Error | An unexpected server condition prevented fulfilment. |
| `501` | Not Implemented | The server does not support the functionality required to fulfil the request. |
| `502` | Bad Gateway | A gateway or proxy received an invalid response from an upstream server. |
| `503` | Service Unavailable | The server is temporarily unable to handle the request, often due to overload or maintenance. |
| `504` | Gateway Timeout | A gateway or proxy did not receive a timely response from an upstream server. |

### 500 vs. 502 vs. 503 vs. 504

- **500:** Something unexpected failed while the server was processing the request.
- **502:** A gateway received an invalid response from an upstream service.
- **503:** The service is temporarily unable to handle requests.
- **504:** A gateway did not receive a timely upstream response.

A `503 Service Unavailable` response may include `Retry-After` to indicate when the client should try again.

## 8. Status code vs. application error details

The status code communicates the HTTP-level outcome. The response body can provide application-specific details, such as which field failed validation.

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

Here:
- `422` communicates the HTTP-level result.
- `Content-Type` identifies the response representation format.
- The JSON body provides application-specific explanation.

HTTP does not prescribe this exact JSON error schema. The API defines its own error representation. An API may also choose to follow the Problem Details format defined in RFC 9457.

## 9. Status codes and retries

A client should not retry every failed request automatically. It should consider the status code, response headers, whether the failure is transient, and the semantics of the operation.

![How to react to HTTP status codes](../assets/04-http-status-codes/03-status-code-retry-guide.png)

| Status / condition | Typical client action |
|---|---|
| `400` | Inspect and correct the request; do not repeat unchanged. |
| `401` | Obtain or refresh valid credentials, then retry only when appropriate. |
| `403` | Check permissions or policy; repeating the same request usually will not help. |
| `404` | Verify the URI or resource identifier. |
| `409` | Resolve the state conflict, then submit an updated request. |
| `429` | Respect `Retry-After` when supplied; reduce request frequency. |
| `500` | Investigate the server failure; retry only under a deliberate policy. |
| `502`, `503`, `504` | May be transient; use bounded retries and backoff where safe. |

### Retry rules worth remembering

1. **Respect `Retry-After`:** `429` and `503` responses may include this field.
2. **Use backoff:** avoid repeatedly hitting an overloaded service. Exponential backoff with jitter is a common strategy.
3. **Consider idempotency:** repeating a non-idempotent operation can create duplicate effects.
4. **Use idempotency keys where supported:** payment and order APIs may provide an API-specific mechanism to protect retries.
5. **Set a retry limit:** retries should be bounded and should fit within the application's overall timeout or deadline.

A `5xx` response is not automatically safe to retry, and a timeout does not prove the server failed to process the request. The server may have completed the operation while the response was lost.

## 10. Common misconceptions

- **All 4xx errors mean the user made a mistake.** The class describes a client-error condition, but the specific reason and remedy depend on the code.
- **401 means forbidden.** `401` concerns missing or invalid authentication credentials; `403` indicates refusal.
- **404 proves that a resource never existed.** It indicates no current representation was found or that the server is not disclosing its existence.
- **202 means the work is complete.** It means the request was accepted for processing, not that the processing has finished.
- **204 means the request failed to return data.** It means the request succeeded and no response content is sent.
- **All redirects behave the same way.** `303`, `307`, and `308` have distinct method-handling semantics.
- **500 and 503 are interchangeable.** `500` is a general unexpected server error; `503` indicates temporary inability to handle the request.
- **Every 5xx response should be retried.** Retry decisions must account for transience, idempotency, deadlines, and `Retry-After`.

## References

### Official standards

- [RFC 9110 - HTTP Semantics, Section 15: Status Codes](https://www.rfc-editor.org/rfc/rfc9110.html#section-15)
- [RFC 6585 - Additional HTTP Status Codes (429 Too Many Requests)](https://www.rfc-editor.org/rfc/rfc6585.html)
- [RFC 9457 - Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)

### Official reference documentation

- [MDN - HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
- [IANA - HTTP Status Code Registry](https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml)

---

← Previous [HTTP Methods](../03-http-methods/README.md) · Next → [HTTP Headers](../05-http-headers/README.md)
