# API Fundamentals

>[!NOTE]
>
> A foundational guide to understanding what APIs are, why they exist, how software systems expose capabilities, and how applications communicate.
> 
> **Scope:** This section introduces API concepts broadly. Detailed HTTP semantics and REST architectural constraints are covered in the following sections, rather than being compressed into this introduction.

[← Back to API Repository](https://github.com/Priya200227/api-and-backend-development/tree/main)

## Overview

Modern software is built from components that collaborate: web applications, mobile apps, databases, payment providers, identity systems, AI services, and internal services. An **Application Programming Interface (API)** defines a controlled way for one software component to use capabilities or data exposed by another.

This section builds the conceptual foundation before moving into HTTP, REST API design, Postman, and FastAPI.

## Learning path

| # | Topic | Core question |
|---|---|---|
| 01 | [What Is an API?](01-what-is-an-api/README.md) | What does an API expose, and why do applications need one? |
| 02 | [Interfaces and Abstractions](02-interface-and-abstractions/README.md) | How does a contract hide implementation complexity? |
| 03 | [Client–Server Architecture](03-client-server-architecture/README.md) | Which component requests, provides, and processes a service? |
| 04 | [How APIs Work](04-how-apis-work/README.md) | What happens from the moment a client makes a call until it receives a result? |
| 05 | [API Types](05-api-types/README.md) | What different API styles and access models exist? |
| 06 | [API Communication](06-api-communication/README.md) | How do systems exchange requests, responses, events, and streams? |

## Concept map

```mermaid
flowchart TD
    A[API Fundamentals] --> B[What is an API?]
    A --> C[Interfaces and Abstractions]
    A --> D[Client–Server Architecture]
    A --> E[How APIs Work]
    A --> F[API Types]
    A --> G[API Communication]
    B --> C --> D --> E
    E --> F --> G
```

## A high-level API interaction

```mermaid
flowchart LR
    C[Client application] -->|Request through an API contract| S[Server application]
    S -->|May read or update| DB[(Database / services)]
    DB --> S
    S -->|Result or error| C
```

The API is the **published interface/contract** through which the client interacts with the server. It is not necessarily a separate physical machine or a single software component.

## Important distinctions

- **API vs. protocol:** an API defines available operations and their contract; a protocol defines rules for communicating. An HTTP API uses HTTP, but APIs can use other protocols and mechanisms.
- **API vs. implementation:** callers depend on the documented interface, not on the provider's internal code or storage design.
- **API vs. endpoint:** an endpoint is a particular network address or operation exposed by an API; not every API is network-based.
- **API vs. database:** an API may access a database, but it is not the database itself.

## Next section

After completing API fundamentals, continue to **HTTP Fundamentals** to study the web's request–response protocol, message structure, methods, status codes, headers, URLs, JSON, cookies, and sessions.

## References

- [MDN: Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)
- [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [Google Cloud: What is an API?](https://cloud.google.com/learn/what-is-an-api)
- [Microsoft: Web API design best practices](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
