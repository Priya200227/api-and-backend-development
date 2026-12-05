# HTTP Methods and CRUD Semantics

> [!NOTE]
>
> **Section:** Mastering HTTP Methods: A REST API Deep Dive - [By ByteMonk](https://youtu.be/KF-3jtGH6Yk?si=x-aREb0jChuKeqZV) (method use cases); REST API Design Like a Senior Engineer - [By System Design Lab](https://youtu.be/BvtIqaiabJA?si=fWE1yQrZGV4gH2iT) (28:52-33:16, 35:06-36:40 and 42:17-43:50).
>
> **Purpose:** Learn how to apply HTTP methods to REST resources, map common CRUD operations to collection and item endpoints, and choose between POST, PUT, PATCH, DELETE and resource-oriented actions when designing an API.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

> [!NOTE]
>
> This chapter focuses on method selection in REST API design. The full HTTP method definitions, safety, idempotency, HEAD, OPTIONS and other protocol details are already covered in [HTTP Fundamentals - HTTP Methods](../../02-http-fundamentals/03-http-methods/README.md).

In the previous chapter, we designed resources and their URI paths. Now we decide **what a client can do at each resource**.

A useful REST API design separates two decisions:

- The **URI identifies the target resource**.
- The **HTTP method communicates the intended operation** on that target.

For example, `/orders` identifies an order collection. `GET` and `POST` express different intentions when sent to that collection. The URI does not need to become `/getOrders` or `/createOrder` to describe those operations.

This chapter applies method semantics to REST resource design. It is not a second HTTP-method reference: use the HTTP Fundamentals chapter linked above for detailed protocol behaviour and definitions.

## 1. Resource first, method second

Start by identifying the resource the client wants to interact with. Then select the method whose standardized semantics match the intended operation.

![HTTP methods applied to collection and item resources](../assets/04-http-methods-and-crud-semantics/01-methods-on-collection-and-item-resources.png)

For a simple orders API, the same resource model supports these operations:

| Target resource | Method | Typical API intention |
|---|---|---|
| `/orders` | `GET` | Retrieve the order collection, subject to the API's access and query rules. |
| `/orders` | `POST` | Submit data to the collection, commonly creating a new order whose URI is assigned by the server. |
| `/orders/42` | `GET` | Retrieve order 42. |
| `/orders/42` | `PUT` | Create or replace the state of order 42 at this known URI, when the API permits it. |
| `/orders/42` | `PATCH` | Apply a defined partial modification to order 42. |
| `/orders/42` | `DELETE` | Remove the current order resource or its association, according to the API contract. |

These are common API design patterns, not a claim that every resource must support every method. A read-only resource, for example, may allow `GET` but reject `POST`, `PUT`, `PATCH` and `DELETE`.

## 2. CRUD is a useful mapping, not the definition of HTTP

CRUD stands for **Create, Read, Update and Delete**. It is a convenient way to describe common data operations in an application. HTTP methods, however, have standardized semantics; they are not direct aliases for SQL statements.

| CRUD concept | Common method(s) | REST API design consideration |
|---|---|---|
| Create | `POST`; sometimes `PUT` | Use `POST` when the server selects the new resource URI. Use `PUT` when the client already knows the target URI and asks to create or replace that resource. |
| Read | `GET` | Apply it to a collection or an individual resource. It must retain safe, read-oriented semantics. |
| Update | `PUT` or `PATCH` | Choose replacement or partial modification based on the request contract. |
| Delete | `DELETE` | Express removal of the target resource's current state or association. It does not dictate the database's physical deletion strategy. |

Do not mechanically translate `INSERT`, `SELECT`, `UPDATE` and `DELETE` SQL statements into HTTP methods. The API should expose domain resources and honour HTTP semantics; its internal implementation may use SQL, events, a cache, another service or a combination of them.

## 3. POST or PUT when creating a resource?

The key design question is **who chooses the URI of the new resource?**

![POST versus PUT when creating a resource](../assets/04-http-methods-and-crud-semantics/02-post-versus-put-resource-creation.png)

### POST to a collection

Use this common pattern when the client submits a new item to a collection and the server assigns its identifier.

```http
POST /orders
Content-Type: application/json

{
  "customer_id": 7,
  "items": [{"product_id": 42, "quantity": 2}]
}
```

A successful creation commonly returns `201 Created`, with a `Location` header identifying the new resource, for example `/orders/105`. The response body may include the created order representation.

### PUT to a known resource URI

Use this pattern when the client knows the target resource URI and asks the server to create or replace the resource state there, if the API allows that behaviour.

```http
PUT /orders/client-order-105
Content-Type: application/json

{
  "customer_id": 7,
  "items": [{"product_id": 42, "quantity": 2}]
}
```

The important distinction is not simply “POST creates, PUT updates.” `POST` asks the target resource to process the submitted content according to its semantics. `PUT` asks that the target resource's state be created or replaced with the state defined by the request content.

For the complete normative definitions, see [RFC 9110 - POST](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.3) and [RFC 9110 - PUT](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.4).

## 4. PUT or PATCH when changing a resource?

Both methods can change a resource, but their request contracts are different.

![PUT replacement compared with PATCH partial modification](../assets/04-http-methods-and-crud-semantics/03-put-versus-patch-contract.png)

| Design question | `PUT` | `PATCH` |
|---|---|---|
| What does the request describe? | The intended state of the target resource after replacement. | Instructions or a document describing partial changes. |
| Typical use | Replace the editable representation of a profile or product. | Change selected fields, such as a product's price. |
| What must the API document? | Which representation is expected and how omitted fields are handled. | The patch-document format and the meaning of each permitted change. |
| Idempotency | Defined as idempotent by HTTP. | Not guaranteed; it depends on the patch operation and API design. |

Example: a client wants to change only a product's price.

```http
PATCH /products/42
Content-Type: application/merge-patch+json

{
  "price": 1199
}
```

This is a partial modification example. The API must define the supported patch format and how the server handles omitted, null or invalid fields. `PATCH` does not define one universal JSON body format. Common formats include [JSON Merge Patch (RFC 7396)](https://www.rfc-editor.org/rfc/rfc7396.html) and [JSON Patch (RFC 6902)](https://www.rfc-editor.org/rfc/rfc6902.html).

For the complete HTTP semantics of `PUT` and `PATCH`, including safety, idempotency and conditional requests, refer to [HTTP Fundamentals - HTTP Methods](../../02-http-fundamentals/03-http-methods/README.md). Concurrency protection with ETags and `If-Match` is covered later in [Idempotency, Retries and Concurrency](../08-idempotency-retries-and-concurrency/README.md).

## 5. When an operation does not fit ordinary CRUD

Not every user action maps neatly to creating, reading, replacing or deleting a main resource. Do not immediately invent an action endpoint. First ask whether the action creates or changes a meaningful resource or relationship.

![Resource-oriented actions and custom action endpoints](../assets/04-http-methods-and-crud-semantics/04-resource-actions-and-custom-methods.png)

### Prefer a resource when the action creates a meaningful thing

For example, liking a post can create a like relationship/resource:

```http
POST /posts/42/likes
```

Removing that like can target the created association:

```http
DELETE /posts/42/likes/7
```

Similarly, cancelling an order may create a cancellation record or resource if that concept has its own status, timestamp, reason or audit history:

```http
POST /orders/42/cancellations
```

The exact resource model depends on the domain. A relationship does not automatically need its own resource; it becomes useful when it has an independent identity, data or lifecycle.

### Use a custom action only when a resource operation is awkward

Some operations are imperative and do not naturally create or modify a separately addressable resource. A custom action can be clearer than forcing the operation into an unsuitable CRUD pattern. One established API design convention uses a colon suffix:

```http
POST /orders/42:cancel
```

This is a design convention, not a universal HTTP requirement. Use custom methods sparingly, keep the target resource clear, document the request and response contract, and use `POST` for operations that change state. Google's [AIP-136 - Custom Methods](https://google.aip.dev/136) provides one formal set of guidelines for this pattern.

![Decision guide for choosing a resource operation](../assets/04-http-methods-and-crud-semantics/05-method-selection-decision-guide.png)

## 6. A practical method-selection workflow

When designing an endpoint, work through these questions in order:

1. **What resource is the client acting on?** Start from the resource model, not from the button label or SQL statement.
2. **Is the target a collection or an individual resource?** For example, `/orders` or `/orders/42`.
3. **What is the intended operation?** Retrieve, submit for processing, replace, partially modify or remove.
4. **Which standardized method matches that intent?** Prefer standard method semantics over inventing action verbs in paths.
5. **What is the API contract?** Define accepted fields, validation rules, response representation and status code.
6. **Could a retry or concurrent update cause a problem?** Consider idempotency, idempotency keys and conditional updates where relevant; see Chapter 08.

## 7. Common design mistakes

| Mistake | Better design approach |
|---|---|
| Putting routine verbs in paths, such as `/getOrders` or `/createOrder`. | Use a resource path such as `/orders` and express the operation with the HTTP method. |
| Assuming `POST` is only for creating records. | Remember that `POST` means resource-specific processing; creation is a common pattern, not its only possible use. |
| Treating `PUT` and `PATCH` as interchangeable. | Define whether the request represents replacement state or a partial modification document. |
| Treating CRUD as a direct map to SQL. | Design the external API contract independently of internal database operations. |
| Using `GET` for a state-changing action. | Use a method whose semantics permit the intended state change. |
| Making every business action a custom verb endpoint. | First check whether the action can be represented as creating, updating or deleting a meaningful resource or relationship. |
| Assuming every endpoint must support every method. | Expose only the operations that make sense for the target resource and the caller's permissions. |

## 8. Quick revision

- A **URI** identifies the target resource; the **HTTP method** communicates the intended operation.
- `GET` reads a collection or item; it must not be used to trigger a state change.
- `POST` asks the target to process content; it commonly creates a subordinate resource whose URI is selected by the server.
- `PUT` creates or replaces the target resource state at a URI known to the client, when supported.
- `PATCH` applies a defined partial modification; the patch format is part of the API contract.
- `DELETE` requests removal of the target resource's current state or association; the storage implementation is a separate concern.
- CRUD is a useful design vocabulary, not a replacement for HTTP method semantics.
- Model business actions as resources when that reflects the domain; use custom actions only when ordinary resource operations do not fit well.

## References

### HTTP standards

- [RFC 9110 - HTTP Semantics, Section 9: Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9)
- [RFC 5789 - PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html)
- [RFC 7396 - JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396.html)
- [RFC 6902 - JSON Patch](https://www.rfc-editor.org/rfc/rfc6902.html)

### API design guidance

- [Google AIP-121 - Resource-oriented design](https://google.aip.dev/121)
- [Google AIP-136 - Custom methods](https://google.aip.dev/136)
- [Microsoft REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md)

### Related chapters

- [HTTP Fundamentals - HTTP Methods](../../02-http-fundamentals/03-http-methods/README.md) - full HTTP method definitions and properties.
- [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md) - how to identify resources, collections, items and relationships.
- [Idempotency, Retries and Concurrency](../08-idempotency-retries-and-concurrency/README.md) - safe retries, idempotency keys and concurrent updates.

---

← Previous [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md) · Next → [API Request-Response Contract](../05-api-request-response-contract/README.md)

