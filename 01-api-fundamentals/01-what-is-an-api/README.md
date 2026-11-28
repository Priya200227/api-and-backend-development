# 01. What Is an API?

## 1. Definition

An **Application Programming Interface (API)** is a defined interface through which one software component can request data or functionality from another component.

An API specifies the operations that are available and the rules for using them. Depending on the API, its contract may describe:

- Available operations or resources.
- Required inputs and accepted data types.
- Expected outputs.
- Error conditions.
- Authentication or permission requirements.
- Communication rules and version compatibility.

An API is a contract between a **consumer** (the caller) and a **provider** (the component exposing the capability).

![What is an API](../assets/01-what-is-an-api.png)

## 2. Why do APIs exist?

Without a defined interface, one application may need to understand another application's internal code, database schema, or deployment details. That creates tight coupling.

APIs provide a controlled boundary. A provider can change its internal implementation while keeping the published contract compatible.

Common reasons for using APIs:

1. **Integration:** connect applications and services built independently.
2. **Reuse:** expose a capability once and allow multiple consumers to use it.
3. **Encapsulation:** keep internal implementation details private.
4. **Controlled access:** define which operations and data consumers may access.
5. **Independent evolution:** allow components to be developed and deployed separately when their contracts remain compatible.

## 3. Restaurant analogy

Imagine a customer ordering food in a restaurant:

- The customer is the **client**.
- The menu and ordering rules describe the available choices and required inputs.
- The waiter acts as an intermediary that accepts the order and communicates it to the kitchen.
- The kitchen is the **provider/implementation** that prepares the food.
- The delivered meal is the **result**.

The customer does not need to know how the kitchen is organized or how each dish is prepared. The customer uses the available interface and follows its rules.

This is an analogy, not a literal mapping: real APIs may have no human intermediary, and an API contract is more precise than a restaurant menu.

## 4. API interaction at a glance

```mermaid
flowchart LR
    A[Client application] -->|Calls an exposed operation| B[API contract]
    B -->|Provider handles the call| C[Implementation]
    C -->|May access| D[(Data / other services)]
    D --> C
    C -->|Result or error| A
```

The API contract defines what the consumer can ask for. The implementation determines how the provider fulfils the request.

## 5. Practical example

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

## 6. APIs are not limited to the web

An API does not automatically mean a REST endpoint or an HTTP request.

Examples include:

| API context | Example |
|---|---|
| Library / package | A Python library exposes functions and classes. |
| Operating system | An OS API lets programs request file, process, or device services. |
| Browser | Browser APIs expose capabilities such as geolocation and storage. |
| Web service | A remote service exposes operations over HTTP or another network protocol. |
| Hardware / platform | A platform API exposes supported capabilities to software. |

## 7. API, endpoint, protocol, and implementation

| Term | Meaning |
|---|---|
| API | The interface/contract exposed to a consumer. |
| Operation | A particular action the API allows a consumer to perform. |
| Endpoint | In a network API, an address at which an operation or resource can be accessed. |
| Protocol | Rules governing communication, such as HTTP. |
| Implementation | Internal code and systems that fulfil the API contract. |
| Consumer / client | The software that uses the API. |
| Provider / server | The software that exposes and fulfils the API. |

## 8. Common misconceptions

- **“Every API is a REST API.”** No. REST is one architectural style used for network APIs.
- **“An API is the same as a database.”** No. An API may expose controlled access to data stored in a database.
- **“An API must be public.”** No. APIs may be private, partner-facing, or publicly available.
- **“An API is always online.”** No. Local libraries and operating-system APIs can be used without a network call.
- **“The API is the code behind the service.”** The API is the exposed contract; the implementation is what fulfils it.

## 9. Quick revision

1. What problem does an API solve?
2. What is the difference between an API contract and its implementation?
3. Why should a consumer avoid depending on a provider's internal database schema?
4. Is a Python library's public function interface an API? Explain.
5. Why is it inaccurate to use “API” and “REST API” as synonyms?

## References

- [Google Cloud: What is an API?](https://cloud.google.com/learn/what-is-an-api)
- [MDN: Web APIs](https://developer.mozilla.org/en-US/docs/Web/API)
- [Microsoft: API design guidance](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

## Navigation

[← API Fundamentals](../README.md) · [Next: Interfaces and Abstractions →](../02-interfaces-and-abstractions/README.md)

