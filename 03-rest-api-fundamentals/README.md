# 03 — REST API Fundamentals

A practical foundation for understanding, designing and consuming REST APIs. Examples use HTTP messages and Python—not Java or Spring Boot.

## Learning objectives
- Explain APIs, REST, HTTP, resources, URIs and endpoints.
- Understand REST's architectural constraints.
- Design resource-oriented endpoints.
- Use GET, POST, PUT, PATCH and DELETE correctly.
- Read HTTP requests, responses, headers and status codes.
- Handle errors, pagination, filtering and sorting.
- Distinguish authentication from authorization.
- Explain API versioning and compatibility.

## Topic map
1. [What is REST?](01-what-is-rest/README.md)
2. [REST architectural constraints](02-rest-architectural-constraints/README.md)
3. [Resources and endpoints](03-resources-and-endpoints/README.md)
4. [REST API design principles](04-rest-api-design-principles/README.md)
5. [CRUD operations](05-crud-operations/README.md)
6. [Request/response lifecycle](06-request-response-lifecycle/README.md)
7. [Error handling](07-error-handling/README.md)
8. [Pagination, filtering and sorting](08-pagination-filtering-sorting/README.md)
9. [API authentication and authorization](09-api-authentication-and-authorization/README.md)
10. [API versioning](10-api-versioning/README.md)

## Learning sequence
```text
API and REST basics
  -> REST constraints
  -> Resources, URIs and endpoints
  -> Design principles and HTTP methods
  -> Request/response lifecycle and headers
  -> Status codes and error handling
  -> Pagination, filtering and sorting
  -> Authentication and authorization
  -> Versioning
  -> Practise in Postman (Section 04)
```

## One example throughout
A fictional Library API:

| Operation | Request |
|---|---|
| List books | `GET /api/v1/books` |
| Get book 42 | `GET /api/v1/books/42` |
| Create book | `POST /api/v1/books` |
| Replace book | `PUT /api/v1/books/42` |
| Partially update | `PATCH /api/v1/books/42` |
| Delete book | `DELETE /api/v1/books/42` |

Example JSON representation:
```json
{
  "id": 42,
  "title": "The Pragmatic Programmer",
  "author": "Andrew Hunt and David Thomas",
  "published_year": 1999,
  "available": true
}
```

## Important distinctions

| Term | Meaning |
|---|---|
| API | Interface/contract through which software components interact |
| REST | Architectural style for distributed systems |
| HTTP | Application-layer request/response protocol |
| Resource | Conceptual entity exposed by an API |
| URI | Identifier for a resource |
| Endpoint | An API access point, commonly method + URL |
| JSON | Common data-interchange format |
| FastAPI | Python framework for building APIs |
| Postman | API client and testing platform |

REST is not a programming language, framework or wire protocol. An API can use HTTP without being RESTful.

## Python quick start
```bash
python -m pip install requests
```
```python
import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1",
    timeout=10
)
response.raise_for_status()
print(response.status_code)
print(response.headers.get("Content-Type"))
print(response.json())
```
JSONPlaceholder is a fake API for practice; simulated write operations should not be assumed to persist.

## References
- [Postman — What Is a REST API? Examples, Uses, and Challenges](https://blog.postman.com/rest-api-examples/)
- [Roy Fielding — REST dissertation](https://www.ics.uci.edu/~fielding/pubs/dissertation/top.htm)
- [IETF RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [IETF RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [MDN — HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [Python Requests documentation](https://requests.readthedocs.io/en/latest/)

## Completion checklist
- [ ] Explain REST without calling it a protocol.
- [ ] Explain the six REST constraints and optional code-on-demand.
- [ ] Design resource-oriented URIs.
- [ ] Explain HTTP method semantics.
- [ ] Read requests, responses, headers and status codes.
- [ ] Explain error handling and pagination.
- [ ] Distinguish authentication and authorization.
- [ ] Explain API versioning.
- [ ] Consume a public API using Python.

