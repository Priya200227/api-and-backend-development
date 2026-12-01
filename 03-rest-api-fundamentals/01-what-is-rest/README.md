# 01 - What Is REST?

> [!NOTE]
>
> **Purpose:** Understand what APIs and REST are, how REST relates to HTTP and JSON, how URIs identify resources and representations describe them, and how clients exchange data with APIs using Python Requests.

[← Back to REST API Fundamentals](../README.md)

## 1. What is an API?

An **Application Programming Interface (API)** is a defined interface that allows software components to request data or functionality from one another.

For example:

- A mobile app requests a user's profile.
- A Python script retrieves sales data.
- A payment service requests that a transaction be processed.

An API defines how a consumer can interact with a provider. The implementation behind the interface can be different from the way the consumer accesses it.

## 2. What does REST mean?

**REST** stands for **Representational State Transfer**. It is an architectural style for distributed systems described by Roy Fielding in his 2000 dissertation.

REST APIs commonly use HTTP, URIs, standard HTTP methods and resource representations such as JSON. REST describes constraints on the interaction and architecture; it is not itself a protocol or implementation framework.

REST is:

- An architectural style defined by a set of constraints.
- Commonly implemented using HTTP.
- Resource-oriented and based on a uniform interface.

REST is not:

- A programming language.
- A framework such as FastAPI or Django.
- A communication protocol like HTTP.
- A requirement to use JSON. JSON is common, but other representation formats can be used.

> **Important:** An API does not become RESTful merely because it uses HTTP and returns JSON. RESTfulness depends on whether the relevant architectural constraints are satisfied. The next chapter examines those constraints in detail.

![How API, REST, HTTP and JSON relate](../assets/01-what-is-rest/01-api-rest-http-json-roles.svg)

## 3. Resource and representation

A **resource** is a conceptual item exposed by an API, such as a user, book, order, product or transaction. A resource is not necessarily one database row. It is the item the API makes addressable and available for interaction.

A **representation** is a way of communicating information about a resource. A resource can have one or more representations, such as JSON or HTML.

Example URI:

```text
https://api.example.com/api/v1/books/42
```

This URI identifies the book resource with the identifier `42`.

Example JSON representation:

```json
{
  "id": 42,
  "title": "The Pragmatic Programmer",
  "author": "Andrew Hunt and David Thomas"
}
```

The URI identifies the resource; the JSON document is one representation of it. Do not treat the resource and its representation as the same thing.

![A resource, its URI and a JSON representation](../assets/01-what-is-rest/02-resource-uri-representation.svg)

Related foundations: [URL, URI and Query Parameters](../../02-http-fundamentals/06-url-uri-and-query-parameters/README.md) and [JSON in HTTP APIs](../../02-http-fundamentals/07-json-in-http-apis/README.md).

## 4. REST vs HTTP vs JSON

| Term | Role |
|---|---|
| API | An interface through which software components interact |
| REST | An architectural style that defines constraints for distributed interactions |
| HTTP | A request/response communication protocol commonly used by REST APIs |
| JSON | One possible data-interchange and representation format |
| FastAPI | A Python framework for implementing APIs |
| Postman | A tool for sending requests and testing APIs |

These concepts operate at different levels. For example, a Python client can send an HTTP request to an API; the API may follow REST constraints; and the response body may contain JSON.

## 5. Request/response flow

A typical client–API interaction can be summarised as:

1. The client sends an HTTP request to the API server.
2. The server processes the request. Depending on the application, this may involve input validation, authentication, authorization and business logic.
3. The application may read from or write to a database or cache when needed.
4. The server returns an HTTP response, commonly containing a status code, headers and an optional body.

![Simplified REST-style API request and response flow](../assets/01-what-is-rest/03-rest-request-response-flow.svg)

This is an illustrative application flow, not a processing sequence prescribed by REST. The exact steps and their order depend on the implementation. Authentication or database access, for example, may not be needed for every request.

## 6. Consume an API using Python

The `requests` library can send HTTP requests and parse JSON responses.

Install it if it is not already available:

```bash
python -m pip install requests
```

Example using the JSONPlaceholder practice API:

```python
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)

print("Status:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))

# Raise an HTTPError for unsuccessful 4xx or 5xx responses.
response.raise_for_status()

# Parse the response body as JSON.
post = response.json()
print("Title:", post["title"])
```

Important details:

- `requests.get()` sends an HTTP GET request.
- `timeout=10` prevents the client from waiting indefinitely for the request to complete.
- `response.status_code` exposes the HTTP status code.
- `response.headers` provides response headers, including `Content-Type` when present.
- `response.raise_for_status()` raises an exception for HTTP 4xx and 5xx responses.
- `response.json()` parses a JSON response body into Python objects. Parsing JSON does not, by itself, establish that the HTTP request succeeded; check the status as well.

For more on HTTP method semantics, see [HTTP Methods](../../02-http-fundamentals/03-http-methods/README.md).

## 7. Where REST APIs are used

REST-style APIs are commonly used for:

- Web and mobile application backends.
- Communication between microservices.
- Cloud services and third-party integrations.
- Payment, mapping and other platform services.
- Data collection and application integration pipelines.

REST is not automatically more secure or faster than every alternative. Performance and security depend on the implementation, workload, network, caching strategy and security controls.

## 8. Key takeaways

- An **API** is a defined interface through which software components interact.
- **REST** is an architectural style, not a protocol or framework.
- **Resources** are identified by URIs.
- A **representation** communicates information about a resource; JSON is one possible format.
- **HTTP** is commonly used to exchange requests and responses with REST APIs.
- Using HTTP and JSON does not, by itself, make an API RESTful.

## References

- [Roy Fielding - Architectural Styles and the Design of Network-based Software Architectures (2000)](https://www.ics.uci.edu/~fielding/pubs/dissertation/top.htm)
- [Postman - What Is a REST API?](https://blog.postman.com/rest-api-examples/)
- [RFC 9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [Python Requests - Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
