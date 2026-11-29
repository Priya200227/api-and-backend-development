# Client-Server Architecture

> [!NOTE]
>
> **Section:** Architecture - [Client-Server Architecture](https://youtu.be/hu7-yvfRHN0?si=y5XjIXAw0slTtUWp)
>
> **Purpose:** Understand how clients request services from servers, how servers process requests and return responses, and how application responsibilities can be organized in two-tier and multi-tier architectures.

[← Back to API Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/01-api-fundamentals)

## 1. Definition

**Client–server architecture** is a computing model in which a client requests a service or resource and a server provides or processes that request.

The client and server are roles, not necessarily separate physical computers. They may run on different machines, in different processes, or-in some development setups-on the same machine.

## 2. Main components

### Client

The client initiates a request. Examples include a web browser, mobile application, desktop application, another backend service, or a script/data pipeline.

The client generally collects input, initiates requests, and presents or uses the returned result.

### Server

The server receives and processes requests. Depending on the application, it may validate input, authenticate and authorize callers, execute business logic, read or update data, call other services, and return a result or error.

### Database and other dependencies

A server may communicate with databases, caches, queues, file storage, or external services. These are supporting components; they are not automatically part of every client–server interaction.

![Basic client-server architecture](../assets/client-server-architecture.png)

The client does not normally need direct access to the server's internal database. The server controls how data is accessed and what is returned.

## 3. Request and response responsibilities

| Client responsibility | Server responsibility |
|---|---|
| Initiate a request | Receive and route the request |
| Supply required inputs | Validate inputs |
| Provide credentials when required | Authenticate and authorize |
| Handle returned data and errors | Execute business logic |
| Display or use the result | Return an appropriate response |

Some validation may occur on both client and server, but server-side validation remains essential because clients cannot be trusted to enforce rules.

## 4. Example: a mobile banking application

1. A customer opens the mobile banking application.
2. The app sends a request to retrieve account information.
3. The server verifies the caller's identity and permissions.
4. The server retrieves permitted information from its data stores.
5. The server returns a response.
6. The mobile application displays the information.

The mobile app is the client. The backend service is the server. A database may store account records, but the app should not need direct database credentials or direct database access.

## 5. Two-tier and multi-tier designs

### Two-tier (conceptual)

A client communicates with a server that handles the main application service. The server may itself use storage, but the simplified model groups the provider side together.

![Two-tier and multi-tier architecture](../assets/two-tier-and-multi-tier.png)

### Multi-tier / n-tier

Responsibilities are split across layers, commonly presentation, application logic, and data access. A database is typically used by the data-access layer.

Separating presentation, application logic, and data access can improve maintainability and scaling, but it also adds operational complexity and network boundaries.

## 6. Does a client always mean a human-facing app?

No. A client can be another service or automated program. Examples include a data pipeline calling a weather API, a payment service calling a fraud-detection service, a scheduled script retrieving exchange rates, or an AI application calling a model-inference API.

## 7. Important characteristics and trade-offs

- **Separation of responsibilities:** clients consume services; servers provide them.
- **Centralized control:** the server can enforce shared business rules and access policies.
- **Multiple consumers:** different clients can use the same server-side capability.
- **Network dependency:** remote calls can fail because of latency, timeouts, connectivity, or server outages.
- **Server capacity:** a server must handle demand, concurrency, and resource limits.
- **Security boundary:** the server must validate and authorize requests; it must not assume the client is trustworthy.

## 8. Common misconceptions

- **A server is always a physical machine.** A server is a role performed by software; it may run in a process, container, VM, or cloud environment.
- **A client is always a browser.** Scripts, services, and mobile apps can be clients.
- **The database is the server.** A database is commonly a dependency used by the application server.
- **Client-side validation is enough.** Server-side validation and authorization are still required.
- **Every request must involve a database.** A server may return cached, computed, static, or externally sourced data.

## References
- [Medium: Client-Server Architecture](https://medium.com/@devharshgupta.com/client-server-architecture-explained-with-examples-diagrams-and-real-world-applications-407e9e04e2d1)
- [Microsoft: N-tier architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier)

---

← Previous [Interface and Abstractions](../02-interface-and-abstractions/README.md) · Next → [How APIs Work](../04-how-apis-work/README.md)
