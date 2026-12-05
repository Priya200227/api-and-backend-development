# Validation and Error Handling

> [!NOTE]
>
> **Section:** REST API Design Like a Senior Engineer - [System Design Lab](https://youtu.be/BvtIqaiabJA?si=fWE1yQrZGV4gH2iT) (37:48-39:07: validation errors; 1:02:45-1:03:58: API error handling).
>
> **Purpose:** Learn how an API checks incoming data, chooses suitable responses when a request cannot be processed, and returns consistent error details that help consumers correct problems.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

An API should not accept every value a client sends. **Validation** checks whether incoming data meets the API's expected format, field rules and business requirements. **Error handling** communicates clearly when a request cannot be completed.

This chapter focuses on the API-design decisions. The full HTTP status-code reference is already covered in [HTTP Fundamentals - Status Codes](../../02-http-fundamentals/04-http-status-codes/README.md), and JSON message structure is covered in [JSON in HTTP APIs](../../02-http-fundamentals/07-json-in-http-apis/README.md).

## 1. What should an API validate?

Validation must happen on the server. Client-side checks can improve user experience, but clients can be modified or bypassed.

For a request that creates an order, an API might check:

| Check | Example rule |
|---|---|
| Required fields | `product_id` and `quantity` must be present. |
| Data types and formats | `product_id` must be an integer; a date must use an accepted format. |
| Allowed values and limits | `quantity` must be greater than zero and within the allowed maximum. |
| Business rules | The product must be available for ordering. |

Use clear, field-specific rules. Do not rely on the client to enforce them, and do not try to make input safe by blindly removing characters. Validate against the requirements of each field.

## 2. Parsing is not validation

These are related but different steps:

- **Parsing** checks whether the incoming content can be read in its declared format. For example, whether the request body is valid JSON.
- **Validation** checks whether the parsed data has the required fields, types, values and business meaning.

A JSON body can be syntactically valid and still contain an invalid quantity. The API should distinguish these cases so the consumer knows what to fix.

![Request validation flow: parse, validate fields and rules, then process or return an error](../assets/05-validation-and-error-handling/01-validation-flow.png)

## 3. Choose an appropriate error status

Use the HTTP status that best describes why the request failed. These are common cases, not an exhaustive status-code guide:

| Status | Typical API use |
|---|---|
| `400 Bad Request` | The request is malformed, such as invalid JSON syntax. |
| `413 Content Too Large` | The request content exceeds the server's accepted size limit. |
| `415 Unsupported Media Type` | The request uses a content format the endpoint does not support. |
| `422 Unprocessable Content` | The content is understood and syntactically valid, but its instructions or values cannot be processed. |
| `409 Conflict` | The request conflicts with the current state of the target resource, such as trying to reserve stock that is no longer available. |

The boundary between `400` and `422`, or between `409` and `422`, depends on the actual failure. Choose a consistent policy and document it. `401` and `403` concern authentication and authorization, not input validation; those are covered in the API security chapter.

## 4. Return useful, consistent error details

A status code tells the client the broad outcome. A structured error body can explain what happened and, where appropriate, identify the field that needs attention.

[RFC 9457 - Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) defines a standard format. A validation response can look like this:

```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json
```

```json
{
  "type": "https://api.example.com/problems/validation-error",
  "title": "Request validation failed",
  "status": 422,
  "detail": "One or more fields contain invalid values.",
  "errors": [
    {
      "pointer": "#/quantity",
      "detail": "Must be greater than zero."
    }
  ]
}
```

The standard members have distinct purposes:

- `type` identifies the kind of problem.
- `title` gives a short, stable summary.
- `status` records the HTTP status code used for this problem response.
- `detail` explains this particular occurrence in human-readable terms.
- `errors` is an example of an application-defined extension for field-level details; it is not a mandatory RFC 9457 member.

Keep the HTTP response status authoritative. Clients should use structured fields for machine decisions rather than trying to interpret the wording of `detail`.

![Problem Details response: status, standard members and field-level extension](../assets/05-validation-and-error-handling/02-problem-details-response.png)

## 5. Error-handling practices

- Return errors in a consistent structure across endpoints.
- Explain what the consumer can correct; identify the affected field when useful.
- Do not expose stack traces, database errors, secrets or internal implementation details.
- Log diagnostic information on the server and use a request/correlation ID when it helps trace a failure.
- Apply request-size and parser limits; validation is also about protecting service resources.

## Quick revision

- **Validation:** checks whether request data meets the API's field and business rules.
- **Parsing:** reads the incoming format; valid JSON does not guarantee valid data.
- **Status code:** communicates the broad failure category.
- **Problem Details:** provides a consistent, machine-readable error representation.
- **Server-side validation is essential;** client-side validation is only an additional convenience.

## References

- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) - request error status codes.
- [RFC 9457 - Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) - standard error response format.
- [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) - server-side validation guidance.

---

← Previous [HTTP Methods and CRUD Semantics](../04-http-methods-and-crud-semantics/README.md) · Next → [Collection Queries and Pagination](../06-collection-queries-and-pagination/README.md)

