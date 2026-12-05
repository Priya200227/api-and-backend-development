# HTTP Methods and CRUD Semantics

> [!NOTE]
>
> **Purpose:** Learn how to apply HTTP methods to REST resources and choose a suitable method for common create, read, update, and delete operations.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

The previous chapter identified resources and their URI paths. This chapter applies HTTP methods to those resources.

> [!NOTE]
>
> This is about method selection in REST API design. The complete HTTP method definitions, safety, idempotency and less common methods are already covered in [HTTP Fundamentals - HTTP Methods](../../02-http-fundamentals/03-http-methods/README.md).

The basic rule is:

- The **URI** identifies the target resource.
- The **HTTP method** communicates the intended operation.

## 1. Apply methods to collection and item resources

For an orders API, the same resource paths can support different operations:

| Target | Method | Common intention |
|---|---|---|
| `/orders` | `GET` | Retrieve the collection. |
| `/orders` | `POST` | Submit a new order to the collection. |
| `/orders/42` | `GET` | Retrieve order 42. |
| `/orders/42` | `PUT` | Create or replace order 42 at this known URI, if supported. |
| `/orders/42` | `PATCH` | Partially modify order 42. |
| `/orders/42` | `DELETE` | Remove order 42 or its current association. |

An API does not have to support every method on every resource.

![HTTP methods applied to collection and item resources](../assets/04-http-methods-and-crud-semantics/01-methods-on-collection-and-item-resources.png)

## 2. CRUD is a useful mapping

CRUD means **Create, Read, Update and Delete**. It is a useful application-level summary, but HTTP methods are not direct aliases for SQL statements.

| CRUD operation | Common HTTP method |
|---|---|
| Create | `POST`; sometimes `PUT` |
| Read | `GET` |
| Update | `PUT` or `PATCH` |
| Delete | `DELETE` |

The API exposes domain operations through HTTP semantics. Internally, it may use SQL, another service, a cache or other implementation details.

## 3. POST or PUT when creating?

A common design distinction is who chooses the new resource URI.

**POST to a collection:** the client submits a new item and the server usually assigns its identifier.

```http
POST /orders
```

A successful creation commonly returns `201 Created` and a `Location` header identifying the new order.

**PUT to a known URI:** the client already knows the target URI and asks the server to create or replace the resource there, if the API supports that behaviour.

```http
PUT /orders/client-order-105
```

![POST versus PUT when creating a resource](../assets/04-http-methods-and-crud-semantics/02-post-versus-put-resource-creation.png)

The distinction is not simply “POST creates, PUT updates.” For the full protocol definitions, use the [HTTP Methods chapter](../../02-http-fundamentals/03-http-methods/README.md).

## 4. PUT or PATCH when changing a resource?

- **PUT** describes the intended state of the target resource after replacement.
- **PATCH** describes a partial modification to the target resource.

For example, changing only a product's price can use a defined PATCH request:

```http
PATCH /products/42
Content-Type: application/merge-patch+json

{
  "price": 1199
}
```

The API must document the patch format and how omitted or `null` fields are handled. PATCH does not prescribe one universal JSON body format.

![PUT replacement compared with PATCH partial modification](../assets/04-http-methods-and-crud-semantics/03-put-versus-patch-contract.png)

## 5. When an action does not fit ordinary CRUD

First consider whether the action creates or changes a meaningful resource or relationship.

For example, liking a post can be represented as creating a like:

```http
POST /posts/42/likes
```

Some operations do not fit naturally into ordinary resource creation, retrieval, update or deletion. A custom action can be used when it makes the API clearer, for example:

```http
POST /orders/42:cancel
```

This colon-style path is one API design convention, not a universal HTTP rule. Use custom actions deliberately rather than creating a verb-based path for every routine operation.

## Quick revision

- Identify the resource first; then choose the method.
- Use `POST` commonly when the server assigns the new resource URI.
- Use `PUT` when the client targets a known URI for creation or replacement.
- Use `PATCH` for a defined partial modification.
- Use resource relationships for actions that create meaningful domain objects.
- Reserve custom action paths for operations that do not fit ordinary resource interactions.

For retries and duplicate-request handling, see [Idempotency, Retries and Concurrency](../09-idempotency-retries-and-concurrency/README.md).

## References

- [RFC 9110 - HTTP Semantics, Section 9: Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9)
- [RFC 5789 - PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html)
- [Google AIP-136 - Custom Methods](https://google.aip.dev/136)

---

← Previous [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md) · Next → [Validation and Error Handling](../05-validation-and-error-handling/README.md)
