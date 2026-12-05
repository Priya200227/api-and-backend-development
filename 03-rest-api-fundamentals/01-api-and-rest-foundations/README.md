# Understanding APIs and REST

> [!NOTE]
>
> **Purpose:** Understand what REST is, how it relates to APIs, HTTP and JSON, and how REST-style APIs identify resources and exchange representations.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

An **API (Application Programming Interface)** is a defined interface through which software components can request data or functionality from one another. The general purpose of APIs and how they work are covered in [API Fundamentals](../../01-api-fundamentals/README.md).

**REST (Representational State Transfer)** is an architectural style for distributed systems. It defines constraints that shape how components interact. REST-style web APIs commonly use HTTP and exchange representations such as JSON, but using HTTP and JSON alone does not make an API RESTful.

## 1. What does REST mean?

Roy T. Fielding described REST in his 2000 doctoral dissertation, *Architectural Styles and the Design of Network-based Software Architectures*.

REST is:

- An **architectural style**, not a programming language or framework.
- A way to structure interactions around identifiable resources and representations.
- Commonly implemented for web APIs using HTTP.

REST is not:

- A protocol like HTTP.
- A framework like FastAPI, Flask or Django.
- A requirement to use JSON.
- A guarantee that an API is automatically secure, fast or scalable.

REST is defined by architectural constraints, not simply by naming endpoints with nouns. The next chapter explains those constraints.

## 2. API, REST, HTTP, JSON and FastAPI

These terms are related, but they have different roles.

| Term | Role |
|---|---|
| **API** | The interface through which software components interact. |
| **REST** | An architectural style that shapes how distributed components interact. |
| **HTTP** | A request–response protocol commonly used by REST-style web APIs. |
| **JSON** | One possible format for representing data exchanged by an API. |
| **FastAPI** | A Python framework for implementing APIs. |
| **Postman** | A tool for sending requests and inspecting API responses. |

![API, REST, HTTP, JSON, FastAPI and Postman have different roles](../assets/01-api-and-rest-foundations/02-api-rest-http-json-and-tools.png)

> [!IMPORTANT]
>
> An API does not become RESTful merely because it uses HTTP and returns JSON. REST also requires the relevant architectural constraints, including a uniform interface. REST representations can use formats other than JSON when supported.

## 3. Resources, URIs and representations

REST organizes interactions around **resources**.

A **resource** is a conceptual item that an API makes identifiable and available for interaction, such as a user, book, order or product. A resource is not necessarily one database row.

A **URI** identifies a resource. For example:

```text
https://api.example.com/v1/books/42
```

This URI identifies the book resource with the identifier `42`.

A **representation** is transferable information about a resource. JSON is a common representation format:

```json
{
  "id": 42,
  "title": "The Pragmatic Programmer",
  "author": "Andrew Hunt and David Thomas"
}
```

The URI identifies the resource; the JSON document describes its state. The client receives the representation, not the server's internal database record.

![A URI identifies a conceptual resource while JSON is one possible representation](../assets/01-api-and-rest-foundations/03-resource-uri-and-representation.png)

For the practical process of identifying entities, relationships, collections and item paths, see [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md).

## Quick revision

- **API:** a defined interface for software interaction.
- **REST:** an architectural style, not a protocol or framework.
- **HTTP:** a common protocol used by REST-style web APIs.
- **JSON:** one possible representation format, not a REST requirement.
- **Resource:** the conceptual item exposed by an API.
- **URI:** identifies a resource.
- **Representation:** transferable information about a resource.

## References

- [Roy T. Fielding - Architectural Styles and the Design of Network-based Software Architectures (2000), Chapter 5: REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
- [MDN - An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)

---

Next → [REST Architectural Constraints](../02-rest-architectural-constraints/README.md)
