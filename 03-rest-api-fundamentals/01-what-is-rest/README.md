# 01 — What Is REST?

## What is an API?
An **Application Programming Interface (API)** is a defined interface that allows software components to request data or functionality from one another. A mobile app may request a profile; a Python script may retrieve sales data; a payment service may request a transaction.

## What does REST mean?
**REST** means **Representational State Transfer**. It is an architectural style for distributed systems introduced by Roy Fielding in his 2000 dissertation. REST APIs commonly use HTTP, URIs, standard HTTP methods and representations such as JSON.

REST is:
- An architectural style with constraints.
- Commonly implemented over HTTP.
- Resource-oriented and based on a uniform interface.

REST is not:
- A programming language.
- A framework such as FastAPI or Django.
- A protocol like HTTP.
- A requirement to use JSON.

## Resource and representation
A **resource** is a conceptual item exposed by an API: a user, book, order, product or transaction. A resource is not necessarily one database row. A resource can have one or more representations.

Example URI:
```text
https://api.example.com/api/v1/books/42
```
Example JSON representation:
```json
{
  "id": 42,
  "title": "The Pragmatic Programmer",
  "author": "Andrew Hunt and David Thomas"
}
```

## REST vs HTTP vs JSON
| Term | Role |
|---|---|
| REST | Architectural constraints and interaction style |
| HTTP | Request/response protocol |
| JSON | One possible representation format |
| FastAPI | Python framework for implementing an API |
| Postman | Tool for sending and testing requests |

## Request/response flow
```text
Client -> HTTP request -> API server
                         -> validate input
                         -> authenticate/authorize
                         -> business logic
                         -> database/cache (if needed)
Client <- HTTP response <- server
```
The response typically includes a status code, headers and an optional body.

## Python example
```python
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)

print(response.status_code)
print(response.headers.get("Content-Type"))
response.raise_for_status()

post = response.json()
print(post["title"])
```
`raise_for_status()` raises an exception for HTTP 4xx/5xx responses. `json()` parses JSON into Python objects.

## Common uses
Web/mobile backends, microservices, cloud services, third-party integrations, payment services, mapping services and data collection pipelines.

REST is not automatically more secure or faster than every alternative. Performance and security depend on implementation, workload, network, caching and controls.

## Key takeaways
- An API is a contract/interface between software components.
- REST is an architectural style, not a protocol.
- Resources are identified by URIs.
- HTTP methods express intended operations.
- JSON is common, but not mandatory.

## References
- [Postman — What Is a REST API?](https://blog.postman.com/rest-api-examples/)
- [Roy Fielding's dissertation](https://www.ics.uci.edu/~fielding/pubs/dissertation/top.htm)
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
- [Requests Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)

