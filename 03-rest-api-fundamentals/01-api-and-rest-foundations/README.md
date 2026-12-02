# Understanding APIs and REST

> [!NOTE]
>
> **Section:** What Is REST API? - [By ByteByteGo](https://youtu.be/-mN3VyJuCjM?si=u-4FWkPW2dTGArYJ) , REST APIs Explained (in 5 minutes) - [By Rayhan's Tech Realm](https://youtu.be/HV5u-HjEFvY)
> 
>**Purpose:** Understand what an API exposes as a software contract, how clients and services communicate, what REST means as an architectural style, and how resources, URIs, representations, and HTTP fit together.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

Modern applications rarely work in isolation. A website, mobile application, scheduled Python job, or another backend service may need to use data or functionality owned by a different system. An **API (Application Programming Interface)** provides a defined way for software components to interact without needing to know each other's internal implementation.

**REST (Representational State Transfer)** is an architectural style for distributed hypermedia systems. It describes constraints that shape how components interact. REST APIs commonly use HTTP, identify resources with URIs and transfer representations such as JSON, but neither HTTP nor JSON alone makes an API RESTful.

## 1. What is an API?

An **API** is a defined interface through which one software component can request data or functionality from another component.

Examples:

- A mobile application requests a user's profile from a backend service.
- A Python data pipeline retrieves sales records from an external service.
- An order service asks a payment service to process a payment.
- An internal analytics application requests aggregated metrics from a reporting service.

An API does not expose every internal detail. It exposes selected operations and defines how consumers are expected to use them.

### An API is a contract

An API contract describes the interaction that consumers can rely on. Depending on the API, the contract can define:

- **Operations:** what requests are available.
- **Inputs:** path parameters, query parameters, headers and request-body fields.
- **Outputs:** response representations and status codes.
- **Rules:** validation, authentication, authorization and error behaviour.

The implementation can change internally as long as the externally visible contract remains compatible with its consumers.

![An API contract connects independent clients to a service without exposing its database](../assets/01-api-and-rest-foundations/01-api-contract-and-client-server.png)

### Why use an API instead of connecting every client directly to a database?

An API creates a controlled boundary between consumers and the system that owns the data or functionality.

| Benefit | Why it matters |
|---|---|
| **Controlled access** | The service can validate requests and enforce authentication and authorization instead of exposing database credentials to clients. |
| **Reuse** | A website, mobile app, automation job and another service can use the same backend capabilities. |
| **Separation of concerns** | Consumers focus on their own interface or workflow; the service owns its business rules and data access. |
| **Independent evolution** | Internal implementation can change without forcing every consumer to change, provided the API contract is preserved. |
| **Interoperability** | Different applications and programming languages can communicate through a documented interface. |

An API does not automatically make a system secure, modular or microservice-based. Those qualities depend on the architecture and the way the API is implemented.

REST builds on the client–server architectural style. The general client–server model is introduced in API Fundamentals. Its role as a REST architectural constraint is covered in the next chapter.

## 3. What does REST mean?

**REST** stands for **Representational State Transfer**. Roy T. Fielding described REST as an architectural style in his 2000 doctoral dissertation, *Architectural Styles and the Design of Network-based Software Architectures*.

REST is defined by architectural constraints, not by a particular programming language, framework, data format, or list of URL conventions. The constraints are intended to produce properties such as separation of concerns, visibility, scalability and evolvability, while involving trade-offs.

> [!TIP]
>
> An architecture describes how the major components of a software system are organized and how they interact. A constraint is a rule or condition that those components and their interactions must satisfy.
>
> So, architectural constraint is a design-level rule that shapes how a software is structured and how its components communicate.
> 
> *REST is not a collection of coding tips. It is an architectural style defined by constraints.* covered in detail - [REST Architectural Constraints](../02-rest-architectural-constraints/README.md)


### REST is

- An **architectural style** for distributed systems.
- A way of structuring interactions around identifiable resources and representations.
- Commonly implemented for web APIs using HTTP semantics.
- Defined by constraints, not simply by naming endpoints with nouns.

### REST is not

- A programming language.
- A web framework such as FastAPI, Flask or Django.
- A transport or application protocol like HTTP.
- A requirement to use JSON.
- A guarantee that an API is automatically secure, fast or scalable.

An API that follows the REST constraints is commonly called a **RESTful API**. In practice, many APIs described as “REST APIs” follow some REST-inspired conventions without implementing every REST constraint. Be precise about that distinction when evaluating an API.

## 4. REST, HTTP, JSON and the tools around them

These terms are related, but they operate at different levels.

| Term | Role | Example |
|---|---|---|
| **API** | The interface or contract through which software components interact. | `GET /books/42` is an operation a service may expose. |
| **REST** | Architectural constraints that shape how distributed components interact. | Resource identification, stateless interaction and a uniform interface. |
| **HTTP** | A request–response protocol commonly used to implement web APIs. | `GET`, `POST`, status codes and HTTP fields. |
| **JSON** | A data-interchange format that can be used as a representation in an HTTP message. | `{"id": 42, "title": "..."}` |
| **FastAPI** | A Python framework used to implement APIs. | Define routes, request models and response handling. |
| **Postman** | A client tool used to send requests and inspect API responses. | Send `GET /books/42` and inspect the result. |

![API, REST, HTTP, JSON, FastAPI and Postman have different roles](../assets/01-api-and-rest-foundations/02-api-rest-http-json-and-tools.png)

> [!IMPORTANT]
> 
> HTTP and JSON are commonly used by REST-style APIs, but their presence does not make an API RESTful. Some APIs use HTTP and JSON to expose operation-oriented endpoints, where clients request specific functions or actions from the server. This is commonly called RPC-style API design. REST, in contrast, organizes interactions around resources and a uniform interface. REST representations also do not have to use JSON; other supported media types can be used.

> [!TIP]
>
> RPC stands for Remote Procedure Call - it is a communication approach where one software component requests that another component execute a particular function or procedure remotely.
>
> IBM describes RPC in essentially these terms: *a process calls a procedure on a remote system, supplies its parameters and receives the results.*

## 5. Resources, URIs and representations

REST is resource-oriented. A **resource** is a conceptual item or concept that can be identified and interacted with. Examples include a user, book, order, product, collection of records or even a time-dependent service such as the current weather.

A resource is not necessarily one database row. It is an abstraction the service exposes. Its internal storage and implementation are hidden behind the interface.

### Resource identifier

A **URI (Uniform Resource Identifier)** identifies a resource. For example:

```text
https://api.example.com/v1/books/42
```

This URI identifies the book resource represented by identifier `42` in this API's resource space.

### Representation

A **representation** communicates information about a resource in a transferable format. A resource may have different representations. JSON is common for APIs, but HTML, XML or other media types can also be used when supported.

Example JSON representation:

```json
{
  "id": 42,
  "title": "The Pragmatic Programmer",
  "author": "Andrew Hunt and David Thomas"
}
```

The URI identifies the resource; the JSON document is a representation of that resource. The client receives the representation, not the server's database row or internal object itself.

![A URI identifies a conceptual resource while JSON is one possible representation](../assets/01-api-and-rest-foundations/03-resource-uri-and-representation.png)

### Resource vs representation vs database record

| Concept | Meaning |
|---|---|
| **Resource** | The conceptual item exposed by the API, such as book 42. |
| **URI** | The identifier used to refer to that resource. |
| **Representation** | A transferable description of the resource's state, such as a JSON object. |
| **Database record** | One possible internal storage structure. It is not the definition of the API resource. |

HTTP deliberately separates identifying a resource from the method semantics used to interact with it. The method communicates the intended operation; the target URI identifies the resource. Detailed URI syntax is covered in [HTTP Fundamentals - URL, URI and Query Parameters](../../02-http-fundamentals/06-url-uri-and-query-parameters/README.md), and message details are covered in [HTTP Request and Response](../../02-http-fundamentals/02-http-request-response/README.md).

## 6. A typical API request–response interaction

A simplified interaction looks like this:

1. A client chooses an API operation and prepares a request.
2. The request identifies the target service and resource. It may include a method, URI, headers and an optional body.
3. The service routes and processes the request. Depending on the operation, it may validate input, authenticate the caller, authorize access and run business logic.
4. The application may read from or write to a database, cache or another service when needed.
5. The service sends an HTTP response. It includes a status code and headers, and may include a representation or error body.
6. The client interprets the response and decides what to do next.

![Simplified API request and response flow](../assets/01-api-and-rest-foundations/04-api-request-response-flow.png)

This is a conceptual application flow, not a mandatory REST processing sequence. Actual implementations can add gateways, middleware, queues, caches and other components, and the exact order of checks varies by application.

## 7. REST architectural constraints - a preview

REST is defined by a set of architectural constraints. Learn their names now; the next chapter explains the rationale, implications and trade-offs of each one.

| Constraint | Core idea |
|---|---|
| **Client–server** | Separate user-interface concerns from data-storage and application concerns. |
| **Stateless** | Each request contains the information needed to understand it; the server does not rely on hidden client-session context from earlier requests. |
| **Cache** | Responses identify whether they can be reused by a cache. |
| **Uniform interface** | Interactions follow a consistent interface. It includes resource identification, manipulation through representations, self-descriptive messages and hypermedia as the engine of application state (HATEOAS). |
| **Layered system** | A client need not know whether it communicates with the origin service directly or through intermediaries. |
| **Code-on-demand** | A server can optionally extend client functionality by transferring executable code. This is the only optional REST constraint. |

![The six REST architectural constraints at a glance](../assets/01-api-and-rest-foundations/05-rest-architectural-constraints-at-a-glance.png)

Do not reduce REST to “stateless + JSON + noun-based URLs”. Those are incomplete shortcuts. In particular, the uniform interface and hypermedia constraints are often simplified or omitted in introductory explanations.

## 8. Consume a REST-style API using Python

The `requests` library can act as an HTTP client. This example sends a GET request to a public practice API and reads the JSON representation returned by the service.

Install Requests if needed:

```bash
python -m pip install requests
```

```python
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url, timeout=10)
response.raise_for_status()

post = response.json()

print("HTTP status:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))
print("Post title:", post["title"])
```

What happens here:

- `requests.get()` sends an HTTP GET request.
- The URL identifies the target resource exposed by the practice API.
- `timeout=10` sets a timeout for the request.
- `raise_for_status()` raises an exception for an unsuccessful HTTP 4xx or 5xx response.
- `response.json()` parses a JSON response body into Python objects.

> [!IMPORTANT]
> 
> Successfully parsing JSON does not mean the HTTP request succeeded. Check the HTTP status separately. This distinction is also covered in [JSON in HTTP APIs](../../02-http-fundamentals/07-json-in-http-apis/README.md).

> [!TIP]
>
> response.json() reads the JSON response body and converts it into Python objects, such as a dictionary or list. This conversion is called parsing.

This is API consumption, not API implementation. We will implement APIs with Python and FastAPI in the later FastAPI section.

## 9. Common misconceptions

| Misconception | Correct understanding |
|---|---|
| “An API is always a REST API.” | APIs can use different architectural styles, protocols and interaction patterns. |
| “REST is HTTP.” | REST is an architectural style; HTTP is a protocol commonly used to implement RESTful web APIs. |
| “Every REST API must return JSON.” | JSON is common, but REST does not mandate it. |
| “A resource is a database row.” | A resource is a conceptual abstraction; a database row is one possible implementation detail. |
| “Using nouns in URLs makes an API RESTful.” | Resource-oriented identifiers are one part of a broader set of architectural constraints. |
| “Stateless means the server stores no data.” | A server can store resource data. Statelessness concerns client-specific interaction context between requests. |
| “An API automatically makes the system secure.” | The service still needs appropriate authentication, authorization, validation and other security controls. |

## 10. Quick revision

- **API:** a defined interface/contract for software interaction.
- **Client:** initiates a request.
- **Server:** receives the request and provides a response.
- **REST:** Representational State Transfer; an architectural style, not a protocol.
- **Resource:** the conceptual item exposed by the API.
- **URI:** identifies the resource.
- **Representation:** transferable information about the resource, often JSON.
- **HTTP:** a common protocol for REST-style API communication.
- **JSON:** one possible representation format, not a REST requirement.
- **FastAPI:** a Python framework for implementing APIs.
- **Postman:** a tool for sending requests and inspecting responses.

> [!NOTE]
>
> A web service whose API conforms to REST's architectural constraints is commonly called a RESTful web service. Its exposed API is commonly called a RESTful API.

## References

- [Roy T. Fielding - Architectural Styles and the Design of Network-based Software Architectures (2000), Chapter 5: REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
- [Requests - Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) - Section 8

---
Next → [Rest Architectural Constraints](../02-rest-architectural-constraints/README.md)
