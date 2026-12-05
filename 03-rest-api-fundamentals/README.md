# REST API Fundamentals

> [!NOTE]
>
> **Purpose:** Learn how to design and evolve REST-style APIs by applying REST's architectural constraints, modeling resources, choosing suitable HTTP methods, and defining predictable API behaviour before implementing APIs with FastAPI.
>
> **Scope:** This section builds on the general API concepts in [API Fundamentals](../01-api-fundamentals/README.md) and the protocol concepts in [HTTP Fundamentals](../02-http-fundamentals/README.md). It focuses on applying those concepts to REST API design. It does not repeat HTTP message anatomy, the full HTTP method or status-code reference, JSON fundamentals, or URI syntax. Framework-specific implementation is covered later in the FastAPI section.

[← Back to API and Backend Development](https://github.com/Priya200227/api-and-backend-development)

---

## Overview

REST (Representational State Transfer) is an architectural style for distributed systems. REST API design organizes interactions around identifiable resources and a consistent interface, commonly implemented using HTTP.

This section moves from the foundations of REST to the practical decisions involved in designing an API that other applications can use reliably. It also introduces selected concerns that arise as APIs grow, such as retries, caching, security, and backward compatibility.

## Learning path

| # | Chapter | Main question |
|---|---|---|
| 01 | [API and REST Foundations](01-api-and-rest-foundations/README.md) | What are APIs, what is REST, and how do the related concepts fit together? |
| 02 | [REST Architectural Constraints](02-rest-architectural-constraints/README.md) | What constraints define REST, and what purpose does each serve? |
| 03 | [Resource Modeling and URI Design](03-resource-modeling-and-uri-design/README.md) | How do we identify API resources and give them clear, stable paths? |
| 04 | [HTTP Methods and CRUD Semantics](04-http-methods-and-crud-semantics/README.md) | How should HTTP methods be applied to REST resources? |
| 05 | [Validation and Error Handling](05-validation-and-error-handling/README.md) | How should an API validate input and communicate failures? |
| 06 | [Collection Queries and Pagination](06-collection-queries-and-pagination/README.md) | How can clients filter, sort, and retrieve large collections in manageable results? |
| 07 | [API Security, Authentication and Authorization](07-api-security-authentication-and-authorization/README.md) | How does an API identify callers and control what they can access? |
| 08 | [API Documentation and OpenAPI](08-api-documentation-and-openapi/README.md) | How can an API's operations and data contracts be described consistently? |
| 09 | [Idempotency, Retries and Concurrency](09-idempotency-retries-and-concurrency/README.md) | How can APIs handle repeated requests and prevent conflicting updates? |
| 10 | [API Performance and Caching](10-api-performance-and-caching/README.md) | How can APIs reduce repeated work, unnecessary requests, and excess data transfer? |
| 11 | [Versioning and Backward Compatibility](11-versioning-and-backward-compatibility/README.md) | How can an API evolve without unexpectedly breaking existing clients? |

## How to use this section

1. Follow the chapters in order. Chapters 01-08 establish the main REST API design concepts.
2. Treat Chapters 09-11 as important next-level topics; revisit them while building and improving practical API projects.
3. Use the examples and diagrams to understand the design decisions rather than memorizing endpoint patterns.
4. Keep the related HTTP and API Fundamentals chapters as references instead of repeating their material here.
5. Apply these concepts when you begin implementing APIs with Python and FastAPI.

## API-wide consistency checklist

A well-designed API should behave predictably across all its endpoints.
Follow consistent conventions when designing new resources and operations.

| Area | Convention |
|---|---|
| Resource naming | Use clear, consistent resource names and collection/item URI patterns. |
| HTTP methods | Use methods according to their intended semantics: GET, POST, PUT, PATCH and DELETE. |
| Path and query parameters | Use paths to identify resources and query parameters to filter, sort and paginate collections. |
| Request and response fields | Use consistent property naming and keep field meanings and data types predictable. |
| Date and time | Use a consistent, documented format, such as RFC 3339 timestamps with time-zone information. |
| Pagination | Follow the same query parameter names and response structure across collection endpoints. |
| Status codes and errors | Return meaningful HTTP status codes and a consistent error structure. |
| API documentation | Keep OpenAPI documentation aligned with the actual API behaviour. |

Use this checklist when adding new endpoints. These are API design conventions,
not additional REST architectural constraints.

Refer to the relevant chapters for details:
- [Resource Modeling and URI Design](03-resource-modeling-and-uri-design/README.md)
- [HTTP Methods and CRUD Semantics](04-http-methods-and-crud-semantics/README.md)
- [Validation and Error Handling](05-validation-and-error-handling/README.md)
- [Collection Queries and Pagination](06-collection-queries-and-pagination/README.md)
- [API Documentation and OpenAPI](08-api-documentation-and-openapi/README.md)
- [Versioning and Backward Compatibility](11-versioning-and-backward-compatibility/README.md)
  
## How this connects to FastAPI

REST Fundamentals focuses on **what to design and why**. FastAPI focuses on **how to implement that design in Python**. The concepts in this section will later connect to FastAPI routes, request and response models, Pydantic validation, dependencies, security, and generated OpenAPI documentation.

You do not need to master every advanced API concern before starting FastAPI. Learn the core design chapters first, then deepen your understanding of reliability, performance, and versioning as your projects require them.

## References

- [Roy Fielding - Architectural Styles and the Design of Network-based Software Architectures](https://www.ics.uci.edu/~fielding/pubs/dissertation/top.htm)
- [Postman Blog](https://blog.postman.com/rest-api-examples/?utm_campaign=global_growth_user_fy26q4_ytbftrad&utm_medium=social_sharing&utm_source=youtube&utm_content=23009)
- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
- [OWASP API Security Top 10](https://owasp.org/API-Security/)
