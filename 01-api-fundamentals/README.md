# API Fundamentals

> A foundational guide to understanding what APIs are, why they exist, how software systems expose capabilities, and how applications communicate.
>
> **Purpose:** Build a clear mental model of APIs—from the interface and contract between software components to the architecture, request lifecycle, API styles, and communication patterns used to exchange data and functionality.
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

![API Fundamentals concept map](assets/api-fundamentals-concept-map.png)

The six topics form a learning path: start with the meaning of an API, understand its interface boundary, learn the client–server roles, follow a request through the system, compare API styles, and then study communication patterns.

## A high-level API interaction

![High-level API interaction](01-api-fundamentals/assets/high-level-api-interaction.png)

The **API contract** is the published interface through which a client interacts with a provider. The server application implements that contract and may access databases, caches, or other services. The API contract is not necessarily a separate physical machine or a single software component.

## Important distinctions

- **API vs. protocol:** an API defines available operations and their contract; a protocol defines rules for communicating. An HTTP API uses HTTP, but APIs can use other protocols and mechanisms.
- **API vs. implementation:** callers depend on the documented interface, not on the provider's internal code or storage design.
- **API vs. endpoint:** an endpoint is a particular network address or operation exposed by an API; not every API is network-based.
- **API vs. database:** an API may access a database, but it is not the database itself.

## References

- [MDN: Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)
- [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [Google Cloud: What is an API?](https://cloud.google.com/learn/what-is-an-api)
- [Microsoft: Web API design best practices](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
