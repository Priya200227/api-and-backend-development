# 04 — API Testing with Postman

A practical guide to exploring, testing and organising REST API requests using Postman.

> **Language note:** API examples in this repository use Python and HTTP. Postman request tests/scripts use Postman's native JavaScript scripting environment. This is not Java or Spring Boot; only a small amount of JavaScript is needed for assertions.

## Learning objectives
- Understand Postman's role as an API client and testing tool.
- Create requests and organise them into collections.
- Use variables and environments instead of hardcoding values.
- Configure headers and authentication.
- Write assertions for status, body and headers.
- Run collections and inspect results.
- Test success paths, validation failures and access-control behaviour.

## Topic map
1. [Postman overview](01-postman-overview/README.md)
2. [Collections and requests](02-collections-and-requests/README.md)
3. [Environments and variables](03-environments-and-variables/README.md)
4. [Headers and authentication](04-headers-and-authentication/README.md)
5. [Writing API tests](05-writing-api-tests/README.md)
6. [Collection Runner](06-collection-runner/README.md)

## Practice APIs
- [JSONPlaceholder](https://jsonplaceholder.typicode.com/) — fake REST API with posts, comments, albums and users. Write operations are simulated; they do not persist.
- [Postman Echo](https://postman-echo.com/) — inspect what request details a server receives.

Do not send real personal data, passwords or production credentials to public demo services.

## Suggested collection
```text
REST API Practice
├── Posts
│   ├── List posts
│   ├── Get post by ID
│   ├── Create post
│   ├── Replace post
│   ├── Update post
│   └── Delete post
└── Negative tests
    ├── Unknown resource
    ├── Invalid input
    └── Missing authentication (when supported by target API)
```

## Suggested workflow
```text
Create workspace
  -> Create collection
  -> Add requests
  -> Create environment
  -> Replace hardcoded values with variables
  -> Configure headers/auth
  -> Add post-response assertions
  -> Run collection
  -> Inspect failures and refine tests
```

## What to inspect after each request
1. Status code
2. Response time and size
3. Response headers
4. Response body
5. Test Results
6. Console output when debugging scripts

A `200` response alone does not prove the returned data is correct. Test the contract, values and error behaviour too.

## References
- [Postman Docs — Getting started](https://learning.postman.com/docs/getting-started/overview/)
- [Postman Docs — Collections](https://learning.postman.com/docs/use/send-requests/create-requests/intro-to-collections/)
- [Postman Docs — Variables](https://learning.postman.com/docs/use/send-requests/variables/variables/)
- [Postman Docs — Authorization](https://learning.postman.com/docs/use/send-requests/authorization/authorization/)
- [Postman Docs — Collection Runner](https://learning.postman.com/docs/tests-and-scripts/running-collections/intro-to-collection-runs/)

