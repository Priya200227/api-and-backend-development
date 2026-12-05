# API Request and Response Contract

> [!NOTE]
>
> **Section:** REST API Design Like a Senior Engineer - [By System Design Lab](https://youtu.be/BvtIqaiabJA?si=fWE1yQrZGV4gH2iT) (12:37-14:36: request and response examples; 35:06-37:47: creation response and where request data belongs; 57:58-1:02:44: consumer-first response design, related data and naming conventions; 1:20:37-1:24:44: separation of API, business and database models) , REST API Crash Course - [By Caleb Curry](https://youtu.be/qbLc5a9jdXo?si=f9FjraGGjwuY187Y) (API endpoints, consumers and consistent interfaces).
>
> **Purpose:** Learn how to define the inputs, outputs, data shapes and expected outcomes that consumers can rely on for each REST operation. Design request and response contracts around consumer needs, keep public API representations separate from internal database models, and make field names and meanings consistent.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

An API operation is useful only when its consumer knows **what to send, what the service may return, and what the result means**. These expectations form the operation's **request and response contract**.

The contract is the agreement at the API boundary. It describes the information exchanged between a consumer and a provider without exposing the provider's internal implementation.

This chapter focuses on designing that agreement. It does **not** repeat the HTTP message format, the complete header catalogue, JSON serialization, HTTP method definitions, or the full status-code reference; those topics already have dedicated chapters.

![An API contract separates the consumer-visible agreement from provider internals](../assets/05-api-request-response-contract/01-api-contract-boundary.png)

## 1. What belongs in an API operation contract?

For each operation, a consumer should be able to discover:

| Contract element | What it defines |
|---|---|
| **Operation** | The capability being requested and the resource it acts on. |
| **Request inputs** | Accepted path and query parameters, headers, and request-body fields. |
| **Input rules** | Field types, requiredness, allowed values, formats, defaults, and limits that the consumer must know. |
| **Successful outcomes** | The possible success status codes, response headers, and response representation, if one is returned. |
| **Error outcomes** | The documented failure categories and the information a consumer can use to respond. Detailed error formats are covered in Chapter 06. |
| **Behavioural expectations** | What the operation means, what it changes, and any guarantees or limitations relevant to the consumer. |

The contract is more than a URL or a JSON example. A sample is useful, but it cannot replace a clear definition of the operation and its field meanings.

### API contract vs. HTTP message structure

These are related but different:

| HTTP message structure | API request/response contract |
|---|---|
| Shows how an HTTP message is arranged on the wire. | Defines what a particular API operation accepts and promises. |
| Explains the method, target, fields, body and message framing. | Explains the meaning, type, constraints and expected outcome of each input and output. |
| Applies to HTTP communication generally. | Applies to a specific API operation or set of operations. |

For the wire-level details, refer to [HTTP Request and Response](../../02-http-fundamentals/02-http-request-response/README.md). This chapter uses those message components to discuss contract design.

## 2. Design from the consumer's need

Start with the task the consumer is trying to complete, not with the tables in the provider's database.

A practical design sequence is:

1. Identify the consumer and the task it needs to complete.
2. Decide which resource or operation supports that task. Resource modeling is covered in [Chapter 03](../03-resource-modeling-and-uri-design/README.md).
3. Identify the information the consumer must provide.
4. Define the useful result the consumer needs to receive.
5. Document the inputs, outputs and expected outcomes consistently.

For example, a mobile feed may need each post's caption, creation time and a small author summary. The API response should be designed around that consumer need rather than returning every column from several database tables.

This does not mean every screen should get a custom endpoint or that every related object must be embedded. It means the contract should have a clear consumer purpose. Detailed response optimization, batching and over-fetching are discussed in [Chapter 09 - API Performance and Caching](../09-api-performance-and-caching/README.md).

## 3. Define the request contract

A request contract describes the information a consumer is allowed or expected to send for an operation.

The request may use several locations for data. Choose each location according to the job that the data performs:

| Location | Contract role | Example |
|---|---|---|
| **Path** | Identifies the target resource or a specific part of the resource hierarchy. | `/posts/42` identifies post 42. |
| **Query** | Refines a collection request or selects a view of the result. | `?sort=recent` asks for a particular ordering. |
| **Headers** | Carry message metadata, representation preferences, credentials or other request context. | `Accept`, `Content-Type`, `Authorization`. |
| **Body** | Carries the submitted representation or data needed for the requested operation. | A new post's caption and upload reference. |

![Choose request input locations by the role of the data](../assets/05-api-request-response-contract/02-request-contract-data-placement.png)

Do not put a value in the body simply because it is data, or in the query simply because it is easy to add. Decide what the value represents and document its role. For detailed header and URI syntax, use the relevant [HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md) and [URL, URI and Query Parameters](../../02-http-fundamentals/06-url-uri-and-query-parameters/README.md) chapters.

### Describe request-body fields precisely

For every field in a request body, document at least what it means and what shape the consumer must send. A useful contract description includes:

- **Name:** the exact field name expected by the API.
- **Type and format:** for example, string, integer, Boolean, array, object, or a documented date-time format.
- **Required or optional:** whether the consumer must provide it.
- **Meaning:** what the field represents; avoid names whose meaning is ambiguous.
- **Allowed values or constraints:** where relevant, define enumerations, ranges, lengths, units or size limits.
- **Default behaviour:** explain what happens when an optional field is omitted.

Example request contract for creating a post:

```http
POST /v1/posts HTTP/1.1
Content-Type: application/json
Accept: application/json
```

```json
{
  "caption": "Morning walk",
  "upload_id": "upload_821"
}
```

| Field | Type | Required? | Meaning |
|---|---|---:|---|
| `caption` | string | Yes | Text displayed with the post. |
| `upload_id` | string | Yes | Identifier of an image that has already been uploaded. |

The table is part of the contract: it tells the consumer what each value means, rather than leaving the consumer to guess from the field name.

### Missing, `null`, and empty values are not interchangeable

A contract should define these cases when they have different meanings:

- **Missing field:** the consumer did not send the property.
- **`null`:** the consumer explicitly sent a null value.
- **Empty value:** the consumer sent an empty string, empty array, or another empty value.
- **Default value:** the provider applies a documented value when the field is omitted.

For example, omitting `caption` might mean “no change” in a partial update, while sending `caption: null` might mean “clear the caption” if the API defines that behaviour. Do not make consumers infer these rules.

The next chapter covers how providers validate incoming requests and report invalid values. This chapter focuses on making the expected input rules explicit in the contract.

## 4. Define the response contract

A response contract tells the consumer what it can rely on after sending a request. Depending on the outcome, it can define:

- The success or failure status that represents the result.
- Response headers that carry useful information or identify another resource.
- The response-body schema, when a body is returned.
- Whether the operation completes immediately or is only accepted for later processing.

The response body is not automatically a copy of the request body, a database row, or the whole collection. Return a representation that describes the result the consumer needs.

### Example: created resource

For the `POST /v1/posts` request above, a successful response could be:

```http
HTTP/1.1 201 Created
Location: /v1/posts/43
Content-Type: application/json
```

```json
{
  "id": "post_43",
  "caption": "Morning walk",
  "created_at": "2026-12-05T08:00:00+00:00",
  "author": {
    "id": "user_7",
    "display_name": "Jane"
  }
}
```

The contract communicates that a post was created, provides its identifier and describes the returned representation. The `Location` header identifies the primary resource created by a `201 Created` response under HTTP semantics. See [RFC 9110, Section 15.3.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.2).

A response does not always need a body. For example, an API may document `204 No Content` for an operation whose successful result needs no representation. For long-running work, a `202 Accepted` response may provide a job or operation resource that the consumer can check later. The precise status-code semantics are covered in [HTTP Status Codes](../../02-http-fundamentals/04-http-status-codes/README.md).

![A response contract defines the outcome, useful headers and optional representation](../assets/05-api-request-response-contract/03-response-contract-outcomes.png)

### Keep response fields predictable

For each response field, document its name, type, meaning and whether it can be absent or null. A consumer should not have to guess whether `created_at` is a Unix timestamp, a date-only value, or a date-time string.

For date-time values representing an instant, RFC 3339 defines a widely used Internet timestamp format, for example `2026-12-05T08:00:00+00:00`. RFC 9557 updates RFC 3339 and clarifies the meaning of `Z`; an API should state the format and offset convention it uses. See [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) and [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.html).

Use one naming convention consistently within an API. `snake_case` and `camelCase` are both common choices; neither is universally mandatory. More important is that the same concept keeps the same name and meaning across endpoints.

## 5. Choose a useful representation for related data

A response may refer to related resources in different ways. The appropriate choice depends on what the consumer needs and how independently the related resource is managed.

| Representation choice | Example | Useful when |
|---|---|---|
| **Identifier only** | `"author_id": "user_7"` | The consumer already knows how to retrieve the related resource, or only needs its identity. |
| **Link/reference** | `"author_url": "/v1/users/user_7"` | The consumer needs a clear way to navigate to the related resource without copying its fields into every response. |
| **Embedded summary** | `"author": {"id": "user_7", "display_name": "Jane"}` | The consumer routinely needs a small, stable subset of related information with the parent representation. |

![Three ways to represent related data in a response](../assets/05-api-request-response-contract/04-related-data-representation-choices.png)

Avoid embedding an entire related object by default. That can duplicate data and couple the parent response to fields the consumer may not need. Conversely, returning only an identifier can force extra requests when the consumer always needs a small summary. Choose deliberately and document the shape.

The System Design Lab video discusses this trade-off in its consumer-first design and related-data sections. Detailed performance consequences such as N+1 requests and over-fetching belong in [Chapter 09](../09-api-performance-and-caching/README.md).

## 6. Keep the API model separate from the database model

The public API schema is the model the consumer is allowed to see. The database schema is an internal choice made by the provider. They can be different.

For example, the API may expose:

```json
{
  "id": "comment_100",
  "text": "Useful explanation"
}
```

while the database stores the text in a column named `body`. The service maps between the API representation and its internal data model.

![The API representation maps through application logic to an internal database model](../assets/05-api-request-response-contract/05-api-model-vs-database-model.png)

Do not automatically expose every database column. Internal fields may be implementation details, security-sensitive values, or simply irrelevant to consumers. Equally, do not make an API field change just because an internal column is renamed.

The API contract should change when the externally visible capability or agreement needs to change-not merely because the provider refactors a table or changes an internal data structure. This separation helps consumers and providers evolve independently.

## 7. Document each operation consistently

A useful operation-level contract entry should answer these questions:

| Area | What to document |
|---|---|
| Purpose | What the operation does and when a consumer should use it. |
| Request target | Method and resource path. Detailed method selection is in [Chapter 04](../04-http-methods-and-crud-semantics/README.md). |
| Inputs | Path/query parameters, required headers, request-body schema, requiredness and field meanings. |
| Success responses | Possible status codes, relevant response headers and response-body schema, if present. |
| Errors | Error outcomes consumers may need to handle. Detailed error design is in [Chapter 06](../06-validation-and-error-handling/README.md). |
| Examples | Representative request and response examples that match the documented schemas. |
| Compatibility | Any promises about optional fields, deprecation or changes that may affect existing consumers. Detailed evolution is in [Chapter 11](../11-versioning-and-backward-compatibility/README.md). |

An API description format such as OpenAPI can make these details machine-readable, but the specification itself is covered later in [Chapter 12 - API Documentation and OpenAPI](../12-api-documentation-and-openapi/README.md).

## 8. Common contract-design mistakes

| Mistake | Better approach |
|---|---|
| Designing the response by copying database tables. | Model the public representation around the consumer's task and keep storage details internal. |
| Returning different field names for the same concept. | Establish a naming convention and reuse it consistently. |
| Leaving requiredness or null behaviour unclear. | Document required, optional, missing and null behaviour explicitly. |
| Returning an undocumented response shape for a status. | Define the expected status, headers and body for each documented outcome. |
| Assuming every successful response has a JSON body. | State when a response has a representation and when it has no content. |
| Embedding every related object. | Choose between an ID, link or focused summary based on consumer needs. |
| Treating a sample JSON object as the whole contract. | Document field meanings, types, constraints and operation behaviour as well as examples. |
| Changing a response field without considering existing clients. | Assess compatibility before changing the published contract. |

## 9. Quick revision

- **API contract:** the consumer-visible agreement for using an API operation.
- **Request contract:** defines the accepted inputs and their meanings.
- **Response contract:** defines the outcomes and the representations or headers the consumer can rely on.
- **Consumer-first design:** start with the consumer's task and required information, not the provider's database tables.
- **Request data placement:** path identifies; query refines; headers describe context; body carries submitted data.
- **Response representation:** the public shape returned by the API; it need not mirror a database row.
- **Missing vs. null:** document the difference whenever it affects behaviour.
- **Consistency:** keep field names, types, date formats and meanings predictable.
- **Internal independence:** change internal storage without breaking the public contract.
- **OpenAPI:** a machine-readable way to describe an HTTP API; detailed coverage comes in Chapter 12.

## References

### Standards and specifications

- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) - response semantics and the `Location` header.
- [RFC 3339 - Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.html), as updated by [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.html) - Internet date-time representation and timestamp extensions.
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) - machine-readable description of HTTP API operations, parameters, request/response schemas and security requirements.

### API design guidance

- [Microsoft - Web API Design Best Practices](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) - resource representations, consumer needs, response formats and API design guidance.
- [Microsoft - RESTful Web API Implementation Best Practices](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-implementation) - separate request/response models from stored data and document the API for consumers.

---

← Previous [HTTP Methods and CRUD Semantics](../04-http-methods-and-crud-semantics/README.md) · Next → [Validation and Error Handling](../06-validation-and-error-handling/README.md)

