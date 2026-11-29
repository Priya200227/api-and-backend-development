# API - Application Programming Interface

> [!NOTE]
>
> **Section:** API - [API design](https://youtu.be/XvFmUE-36Kc?si=JSilIQmb48m4VHzF)
>
> **Purpose:** Understand what an API is, why software systems use defined interfaces, and how a consumer interacts with a provider through an API contract without depending on its internal implementation.

[← Back to API Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/01-api-fundamentals)

---
## What is an API?

An **Application Programming Interface (API)** is a defined interface through which one software component can request data or functionality from another component.

An API specifies the operations that are available and the rules for using them. Depending on the API, its contract may describe:

- Available operations or resources.
- Required inputs and accepted data types.
- Expected outputs.
- Error conditions.
- Authentication or permission requirements.
- Communication rules and version compatibility.

An API is a contract between a **consumer** (the caller) and a **provider** (the component exposing the capability).

## Why do APIs exist?

Without a defined interface, one application may need to understand another application's internal code, database schema, or deployment details. That creates tight coupling.

APIs provide a controlled boundary. A provider can change its internal implementation while keeping the published contract compatible.

Common reasons for using APIs:

1. **Integration:** connect applications and services built independently.
2. **Reuse:** expose a capability once and allow multiple consumers to use it.
3. **Encapsulation:** keep internal implementation details private.
4. **Controlled access:** define which operations and data consumers may access.
5. **Independent evolution:** allow components to be developed and deployed separately when their contracts remain compatible.

## Restaurant analogy

Imagine a customer ordering food in a restaurant:

- The customer is the **client**.
- The menu and ordering rules describe the available choices and required inputs.
- The waiter acts as an intermediary that accepts the order and communicates it to the kitchen.
- The kitchen is the **provider/implementation** that prepares the food.
- The delivered meal is the **result**.

![What is an API? Restaurant analogy](../assets/what-is-an-api.png)

The customer does not need to know how the kitchen is organized or how each dish is prepared. The customer uses the available interface and follows its rules.

This is an analogy, not a literal mapping: real APIs may have no human intermediary, and an API contract is more precise than a restaurant menu.

## API interaction at a glance

![API interaction at a glance](../assets/api-interaction-at-a-glance.png)

The API contract defines what the consumer can ask for. The implementation determines how the provider fulfils the request.

## Practical example

Suppose an e-commerce application needs to display a customer's order history.

A conceptual API operation might be:

```http
GET /customers/42/orders
```

The consumer needs to know:

- Which operation to call.
- What customer identifier to provide.
- What response structure to expect.
- What errors may occur, such as an unknown customer or insufficient permission.

The consumer does **not** need direct access to the provider's database tables or knowledge of the SQL query used internally.

A simplified response might look like:

```json
{
  "customer_id": 42,
  "orders": [
    {
      "order_id": 9001,
      "status": "shipped"
    }
  ]
}
```

This is an illustrative HTTP API example. The exact URL, method, authentication, and response format depend on the API's actual contract.

## APIs are not limited to the web

An API does not automatically mean a REST endpoint or an HTTP request.

| API context | Example |
|---|---|
| Library / package | A Python library exposes functions and classes. |
| Operating system | An OS API lets programs request file, process, or device services. |
| Browser | Browser APIs expose capabilities such as geolocation and storage. |
| Web service | A remote service exposes operations over HTTP or another network protocol. |
| Hardware / platform | A platform API exposes supported capabilities to software. |

## API, endpoint, protocol, and implementation

| Term | Meaning |
|---|---|
| API | The interface/contract exposed to a consumer. |
| Operation | A particular action the API allows a consumer to perform. |
| Endpoint | In a network API, an address at which an operation or resource can be accessed. |
| Protocol | Rules governing communication, such as HTTP. |
| Implementation | Internal code and systems that fulfil the API contract. |
| Consumer / client | The software that uses the API. |
| Provider / server | The software that exposes and fulfils the API. |

## Common misconceptions

- **“Every API is a REST API.”** No. REST is one architectural style used for network APIs.
- **“An API is the same as a database.”** No. An API may expose controlled access to data stored in a database.
- **“An API must be public.”** No. APIs may be private, partner-facing, or publicly available.
- **“An API is always online.”** No. Local libraries and operating-system APIs can be used without a network call.
- **“The API is the code behind the service.”** The API is the exposed contract; the implementation is what fulfils it.

## References

- [IBM: What is an API?](https://www.ibm.com/think/topics/api)
- [MDN: Web APIs](https://developer.mozilla.org/en-US/docs/Web/API)
- [AWS: What is an API?](https://aws.amazon.com/what-is/api/)

---

**Next →** [Interfaces and Abstractions](../02-interface-and-abstractions/README.md)
