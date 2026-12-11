# Middleware, CORS and Application Lifespan in FastAPI

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals)

> [!NOTE]
> **Sources:** Brad Traversy - [FastAPI Issue Tracker](https://github.com/bradtraversy/fastapi-issue-tracker) · Tech With Tim - [FastAPI Photo/Video Sharing](https://github.com/techwithtim/FastAPIPhotoVideoSharing) · NeuralNine - FastAPI Full Crash Course (synchronous and asynchronous endpoints).
>
> **Purpose:** Understand middleware execution, cross-origin browser requests, and application startup/shutdown management. Connect these concepts to the timing middleware in Traversy and the database table-creation lifespan in Tech With Tim.

## 1. Middleware: code around a request

Middleware is code that runs around the request/response process. It can inspect or modify the incoming request, call the next part of the application, inspect or modify the response, and then return it.

Common uses include:

- Request timing.
- Request/response logging.
- Correlation IDs.
- CORS handling.
- Security-related headers.

Middleware is not the same as a route handler. A route handles a particular path and method; middleware can apply across many or all HTTP requests.

## 2. Timing middleware in Traversy

The project defines:

```python
import time
from fastapi import Request

async def timing_middleware(request: Request, call_next):
    start = time.perf_counter()

    response = await call_next(request)

    response.headers["X-Process-Time"] = (
        f"{time.perf_counter() - start:.4f}s"
    )

    return response
```

Step by step:

1. Record the start time using a high-resolution performance counter.
2. Call `await call_next(request)` to continue processing.
3. Receive the response from the next middleware or endpoint.
4. Calculate elapsed time.
5. Add the elapsed duration to the `X-Process-Time` response header.
6. Return the response.

The middleware is registered in Traversy's `main.py`:

```python
app.middleware("http")(timing_middleware)
```

![Middleware request and response lifecycle](../assets/10-middleware-cors-and-lifespan/01-middleware-and-lifespan.svg)

## 3. What is CORS?

CORS stands for Cross-Origin Resource Sharing.

A browser considers a request cross-origin when the scheme, host or port differs between the frontend and backend.

Example:

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`

The browser may block frontend JavaScript from reading the response unless the backend returns appropriate CORS headers.

CORS is a browser-enforced cross-origin policy. It is not authentication or authorization.

## 4. Configure CORSMiddleware

FastAPI provides Starlette's CORS middleware:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)
```

Important settings:

| Setting | Purpose |
|---|---|
| `allow_origins` | Which frontend origins can access the API from a browser. |
| `allow_credentials` | Whether browser credentials such as cookies can be included. |
| `allow_methods` | Which HTTP methods are allowed cross-origin. |
| `allow_headers` | Which request headers the browser may send. |

### Important correction to Traversy's source configuration

The checked-in Traversy `main.py` uses wildcard origins and also sets `allow_credentials=True`.

For credentialed CORS requests, configure explicit allowed origins rather than using `["*"]`. Use the real frontend origin(s) in production. CORS should not be opened broadly without a reason.

CORS does not prevent non-browser clients such as curl or Python scripts from calling an API. It is not an API firewall.

## 5. Application lifespan

Some resources should be prepared once when the application starts and cleaned up when it shuts down.

Examples:

- Database engines and connection pools.
- Shared HTTP clients.
- ML model loading.
- Message-broker clients.
- Application-wide caches.

FastAPI supports an async context manager for lifespan:

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create or initialise resources
    await create_db_and_tables()

    yield

    # Shutdown: release resources if needed

app = FastAPI(lifespan=lifespan)
```

The code before `yield` runs at startup. The application serves requests while execution is suspended at `yield`. The code after `yield` runs during shutdown.

Tech With Tim uses lifespan to create database tables:

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield
```

This sample does not add explicit engine disposal after `yield`; a fuller application should define appropriate resource cleanup.

## 6. Lifespan is different from a per-request dependency

| Lifespan | Request dependency |
|---|---|
| Runs around the whole application lifetime | Runs when a request needs the dependency |
| Useful for application-wide resources | Useful for per-request resources such as DB sessions |
| Can initialise a shared engine or load a model | Should create a separate session for an individual request |

For example, the database engine can be application-wide, but the application should normally create a distinct SQLAlchemy session for each request or unit of work.

## 7. Synchronous and asynchronous endpoints

NeuralNine revisits the distinction between `def` and `async def`.

### Synchronous endpoint

```python
@app.get("/status")
def get_status():
    result = blocking_operation()
    return {"result": result}
```

FastAPI runs ordinary synchronous path-operation functions in a thread pool. This is suitable for many synchronous libraries.

### Asynchronous endpoint

```python
@app.get("/status")
async def get_status():
    result = await async_operation()
    return {"result": result}
```

An asynchronous endpoint can yield control while waiting for an awaitable I/O operation, allowing the event loop to make progress on other tasks.

### What does await do?

`await` pauses the current coroutine until the awaitable completes, while allowing the event loop to run other ready tasks.

It does not make CPU-heavy work automatically parallel.

### Practical selection

| Work | Typical choice |
|---|---|
| Synchronous library call | `def` endpoint or a thread-pool strategy |
| Async HTTP client call | `async def` with `await` |
| Async SQLAlchemy session | `async def` with `await` |
| CPU-heavy processing | Separate process, worker or suitable compute service |
| Blocking third-party SDK inside `async def` | Check whether it blocks; use async support or offload it |

The Tech With Tim upload endpoint calls the ImageKit SDK using a normal synchronous method inside an `async def` handler. If that SDK call blocks, it can block the event loop. This is worth evaluating rather than assuming that an `async def` function makes every operation asynchronous.

## 8. FastAPI application configuration: putting it together

A simplified application composition:

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(
    title="Example API",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"]
)

app.middleware("http")(timing_middleware)

app.include_router(users_router)
app.include_router(posts_router)
```

This is a conceptual composition example. The router and resource functions must be defined in the application modules before this code can run.

## 9. Important concepts not completed by these videos

These are useful next topics, but do not mark them as completed just because they appear in a quick-reference sheet:

- Automated testing using pytest and FastAPI TestClient.
- Background tasks and task queues.
- WebSockets and Server-Sent Events.
- Streaming responses for LLM output.
- Headers and cookies as endpoint parameters.
- Rate limiting.
- Pydantic Settings and structured application configuration.
- Database migrations with Alembic.
- Production deployment and observability.

## 10. Quick revision

- Middleware wraps request/response processing and can add cross-cutting behaviour.
- Timing middleware can add a custom response header.
- CORS controls browser cross-origin access; it is not authentication.
- Credentialed CORS needs explicit allowed origins.
- Lifespan manages startup and shutdown work.
- Use application lifespan for shared resources; use dependencies for per-request resources.
- `async def` and `await` help with asynchronous I/O, not automatic CPU parallelism.
- Blocking libraries can still block an event loop even when called inside `async def`.

## References

- [Traversy Media - FastAPI Issue Tracker](https://github.com/bradtraversy/fastapi-issue-tracker)
- [Tech With Tim - FastAPI Photo/Video Sharing](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
- [FastAPI - Middleware](https://fastapi.tiangolo.com/tutorial/middleware/)
- [FastAPI - CORS](https://fastapi.tiangolo.com/tutorial/cors/)
- [FastAPI - Lifespan](https://fastapi.tiangolo.com/advanced/lifespan/)
- [FastAPI - Async](https://fastapi.tiangolo.com/async/)

---

**Previous →** [Authentication and Authorization](../09-authentication-and-authorization/README.md)

**Next →** [FastAPI Fundamentals Index](../README.md)
