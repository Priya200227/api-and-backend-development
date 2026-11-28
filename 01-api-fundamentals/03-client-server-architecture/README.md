# 03. Client–Server Architecture

## 1. Definition

**Client–server architecture** is a computing model in which a client requests a service or resource and a server provides or processes that request.

The client and server are roles, not necessarily separate physical computers. They may run on different machines, in different processes, or—in some development setups—on the same machine.

## 2. Main components

### Client

The client initiates a request. Examples include:

- A web browser.
- A mobile application.
- A desktop application.
- Another backend service.
- A script or data pipeline.

The client is generally responsible for collecting user input, initiating requests, and presenting or using the returned result.

### Server

The server receives and processes requests. Depending on the application, it may:

- Validate input.
- Authenticate the caller and check permissions.
- Execute business logic.
- Read or update data.
- Call other services.
- Return a result or an error.

### Database and other dependencies

A server may communicate with databases, caches, queues, file storage, or external services. These are supporting components; they are not automatically part of every client–server interaction.

## 3. Basic architecture

```mermaid
flowchart LR
    C[Client<br/>Web / Mobile / Script] -->|Request| S[Server<br/>API + application logic]
    S -->|Response| C
    S <--> D[(Database)]
    S <--> X[Other services]
```

The client does not normally need direct access to the server's internal database. The server controls how data is accessed and what is returned.

## 4. Request and response responsibilities

| Client responsibility | Server responsibility |
|---|---|
| Initiate a request | Receive and route the request |
| Supply required inputs | Validate inputs |
| Provide credentials when required | Authenticate and authorize |
| Handle returned data and errors | Execute business logic |
| Display or use the result | Return an appropriate response |

Responsibilities vary by architecture. For example, some validation may occur on both client and server, but server-side validation remains essential because clients cannot be trusted to enforce rules.

## 5. Example: a mobile banking application

1. A customer opens the mobile banking application.
2. The app sends a request to retrieve account information.
3. The server verifies the caller's identity and permissions.
4. The server retrieves permitted information from its data stores.
5. The server returns a response.
6. The mobile application displays the information.

The mobile app is the client. The backend service is the server. A database may store account records, but the app should not need direct database credentials or direct database access.

## 6. Two-tier and multi-tier designs

### Two-tier (conceptual)

A client communicates with a server that handles the main application service. The server may itself use storage, but the simplified model groups the provider side together.

### Multi-tier / n-tier

Responsibilities are split across layers or services.

```mermaid
flowchart LR
    A[Presentation<br/>Browser / Mobile] --> B[Application<br/>API / Business logic]
    B --> C[Data access layer]
    C --> D[(Database)]
```

Separating presentation, application logic, and data access can improve maintainability and scaling, but it also adds operational complexity and network boundaries.

## 7. Does a client always mean a human-facing app?

No. A client can be another service or automated program.

Examples:

- A data pipeline calls a weather API.
- A payment service calls a fraud-detection service.
- A scheduled script retrieves exchange-rate data.
- An AI application calls a model-inference API.

## 8. Important characteristics and trade-offs

- **Separation of responsibilities:** clients focus on consuming services; servers provide them.
- **Centralized control:** the server can enforce shared business rules and access policies.
- **Multiple consumers:** different clients can use the same server-side capability.
- **Network dependency:** remote calls can fail because of latency, timeouts, connectivity, or server outages.
- **Server capacity:** a server must handle demand, concurrency, and resource limits.
- **Security boundary:** the server must validate and authorize requests; it must not assume the client is trustworthy.

## 9. Common misconceptions

- **A server is always a physical machine.** A server is a role performed by software; it may run in a process, container, VM, or cloud environment.
- **A client is always a browser.** Scripts, services, and mobile apps can be clients.
- **The database is the server.** A database is commonly a dependency used by the application server.
- **Client-side validation is enough.** Server-side validation and authorization are still required.
- **Every request must involve a database.** A server may return cached, computed, static, or externally sourced data.

## 10. Quick revision

1. What distinguishes a client from a server?
2. Can one backend service be a client of another service?
3. Why should a mobile app generally not connect directly to a production database?
4. What responsibilities belong on the server?
5. What additional complexity can multi-tier architecture introduce?

## References

- [MDN: Client-server overview](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Client-Server_overview)
- [Microsoft: N-tier architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier)

## Navigation

[← Previous: Interfaces and Abstractions](../02-interfaces-and-abstractions/README.md) · [API Fundamentals](../README.md) · [Next: How APIs Work →](../04-how-apis-work/README.md)

