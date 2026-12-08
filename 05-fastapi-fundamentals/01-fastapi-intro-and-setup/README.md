# 01. FastAPI Introduction and Setup

> [!NOTE]
> **Source:** [FastAPI Philosophy | How to set up FastAPI | Installation and Code Demo — CampusX (Video 2)](https://youtu.be/lXx-_1r0Uss?si=YyjT66uAUUp2jSmX)
>
> **Purpose:** Understand what FastAPI is, the roles of Starlette and Pydantic, the ASGI/Uvicorn execution environment, and FastAPI's focus on development speed, validation and automatic documentation. Set up a local application and create your first GET endpoints.

[← Back to FastAPI Fundamentals](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals) · [← Back to repository](https://github.com/Priya200227/api-and-backend-development)

## 1. What is FastAPI?

**FastAPI is a Python web framework for building HTTP APIs using standard Python type hints.** It provides path-operation routing, request handling, validation integration, dependency injection and automatic OpenAPI documentation.

FastAPI is an implementation tool. It does not replace HTTP or REST:

| Concept | Role |
|---|---|
| HTTP | Protocol used to exchange requests and responses |
| REST | Architectural style for designing resource-oriented APIs |
| FastAPI | Python framework used to implement HTTP APIs |
| Pydantic | Data validation and serialization library integrated with FastAPI |
| Starlette | ASGI web framework/toolkit that FastAPI is built on |
| Uvicorn | ASGI server that runs the FastAPI application |

## 2. What happens inside a FastAPI application?

FastAPI builds on two important libraries introduced in the video:

- **Starlette** provides the underlying ASGI web capabilities, including HTTP request/response handling and routing foundations.
- **Pydantic** validates and serializes structured data using Python type annotations and models. It becomes especially visible when we start defining request bodies and response models.

The application is run by an **ASGI server**, commonly Uvicorn. ASGI is the standard interface between an async Python web server and an application; it is not the same kind of protocol as HTTP.

![FastAPI building blocks](../assets/01-fastapi-introduction-and-setup/01-fastapi-building-blocks.svg)

### The roles are different

| Component | Responsibility |
|---|---|
| Uvicorn | Listens for connections and runs the ASGI application |
| ASGI | Defines how the server and Python application communicate asynchronously |
| FastAPI | Matches incoming requests to path operations and coordinates API features |
| Starlette | Supplies the underlying ASGI web toolkit and request/response capabilities |
| Pydantic | Validates and serializes structured data according to declared schemas |
| Your endpoint function | Executes the application logic you write |

> [!IMPORTANT]
> Python does not need to “understand HTTP” directly. Uvicorn receives HTTP traffic and calls the FastAPI ASGI application using the ASGI interface. FastAPI/Starlette handle the web request and pass the relevant values to your Python endpoint function.

## 3. FastAPI's design philosophy

The video groups its philosophy into two goals.

### A. Fast to run

FastAPI is designed for high-performance API workloads. Its ASGI foundation and Python's `async` / `await` support make it possible to handle many I/O-bound requests concurrently when the code and libraries cooperate with asynchronous execution.

Examples of I/O waits include:

- Waiting for an asynchronous database query.
- Waiting for another HTTP API to respond.
- Waiting for an asynchronous network operation.

### B. Fast to code

FastAPI aims to reduce repetitive code and make API behaviour easier to describe. The video highlights:

- **Type hints and validation:** declared types help FastAPI and Pydantic validate incoming data.
- **Automatic documentation:** FastAPI builds an OpenAPI schema and interactive documentation from the application.
- **Ecosystem integration:** FastAPI can work with database libraries, authentication tools and machine-learning libraries.

![Async I/O concurrency](../assets/01-fastapi-introduction-and-setup/03-async-io-concurrency.svg)

> [!WARNING]
> `async def` does not automatically make every operation faster or execute CPU work in parallel. It helps the event loop make progress on other tasks while the current task is waiting on an awaitable I/O operation. Blocking code inside an async endpoint can still block the event loop. CPU-heavy model inference needs a suitable execution strategy of its own. Your current `def` endpoints are valid; FastAPI supports both `def` and `async def`. Use `async def` when the libraries you call support `await`; FastAPI runs synchronous path-operation functions in a thread pool.

## 4. WSGI vs ASGI — beginner-level distinction

The video compares the older WSGI interface with ASGI:

| WSGI | ASGI |
|---|---|
| Synchronous Python web-server interface | Asynchronous-capable Python server/application interface |
| Designed around synchronous request/response calls | Supports async applications and protocols such as HTTP and WebSocket |
| Common in traditional Flask deployments | Used by FastAPI and Starlette |

**Important clarification:** WSGI does not mean a Flask server can only serve one request at a time. A WSGI server can handle multiple requests using threads or worker processes. The key distinction is that WSGI applications use a synchronous interface, while ASGI supports asynchronous applications and I/O concurrency.

## 5. Install FastAPI and create a project

The commands below use Windows PowerShell and a project-local virtual environment.

```powershell
# Create and enter the project directory
mkdir fastapi-learning
cd fastapi-learning

# Create a virtual environment
python -m venv .venv

# Activate it in PowerShell
.\.venv\Scripts\Activate.ps1

# Install FastAPI with its standard optional dependencies
python -m pip install --upgrade pip
python -m pip install "fastapi[standard]"
```

`fastapi[standard]` includes the FastAPI CLI and Uvicorn's standard extras, which are useful for local development. The separate installation style shown in some tutorials (`fastapi`, `uvicorn`, `pydantic`) is also possible, but the standard extra is a convenient starting point.

## 6. Your first FastAPI application

The following is your uploaded `main.py`, with the two routes you created.

```python
from fastapi import FastAPI

app = FastAPI()  # Create the FastAPI application instance


@app.get("/")
def hello():
    # Runs when a GET request matches the root path
    return {"message": "Hello World!"}


@app.get("/about")
def about():
    # Runs when a GET request matches /about
    return {"message": "This is a FastAPI application."}
```

### Understand each part

| Code | Meaning |
|---|---|
| `from fastapi import FastAPI` | Imports the FastAPI class |
| `app = FastAPI()` | Creates the application object that the ASGI server will run |
| `@app.get("/")` | Registers a path operation for `GET /` |
| `def hello():` | Defines the Python function FastAPI calls when that operation matches |
| `return {...}` | Returns a Python dictionary; FastAPI serializes it as a JSON response |
| `@app.get("/about")` | Registers another path operation for `GET /about` |

A **path operation** combines an HTTP method and a path. The decorator registers the function; it does not execute the function immediately. The function is called when a matching request arrives.

![First application request flow](../assets/01-fastapi-introduction-and-setup/02-first-app-request-flow.svg)

## 7. Run the application

From the directory containing `main.py`, run:

```powershell
uvicorn main:app --reload
```

Read `main:app` as:

- `main` — the Python module, usually the file `main.py`.
- `app` — the FastAPI application object created inside that module.
- `--reload` — restart the development server when source files change.

The FastAPI CLI is another supported development option:

```powershell
fastapi dev main.py
```

> [!WARNING]
> Use auto-reload for local development only. It is not a production deployment setting.

## 8. Test the two endpoints and explore the documentation

With the server running, open:

| URL | What you should see |
|---|---|
| `http://127.0.0.1:8000/` | `{"message":"Hello World!"}` |
| `http://127.0.0.1:8000/about` | `{"message":"This is a FastAPI application."}` |
| `http://127.0.0.1:8000/docs` | Interactive Swagger UI documentation |
| `http://127.0.0.1:8000/redoc` | ReDoc documentation interface |
| `http://127.0.0.1:8000/openapi.json` | Raw OpenAPI schema generated by FastAPI |

Swagger UI is not the API itself. It is a browser interface that reads the generated OpenAPI description and lets you explore and send requests to your API.

## 9. What this lesson covered — and what comes next

**Covered in this chapter:**

- What FastAPI is and where it fits relative to HTTP and REST.
- Starlette, Pydantic, ASGI and Uvicorn at a conceptual level.
- FastAPI's “fast to run” and “fast to code” goals.
- A local virtual environment and package installation.
- A FastAPI application instance and two GET path operations.
- Running the app and exploring `/docs`, `/redoc` and `/openapi.json`.

**Not covered yet:** HTTP methods beyond GET in FastAPI, path/query parameters, request bodies, Pydantic request models, response models, dependencies, databases and authentication. These belong in later lessons; this first app does not use a Pydantic model yet.

### Next topic — HTTP Methods in FastAPI

Continue with [CampusX Video 3: HTTP Methods in FastAPI](https://www.youtube.com/playlist?list=PLKnIA16_RmvZ41tjbKB2ZnwchfniNsMuQ). Focus on how FastAPI maps HTTP methods such as GET and POST to path operations. The detailed HTTP method semantics have already been covered in [HTTP Fundamentals — HTTP Methods](../../02-http-fundamentals/03-http-methods/README.md).

## 10. References

### Video source

- [CampusX — FastAPI Philosophy | How to set up FastAPI | Installation and Code Demo (Video 2)](https://youtu.be/lXx-_1r0Uss?si=YyjT66uAUUp2jSmX)
  - 00:00–05:02 — FastAPI introduction; Starlette and Pydantic.
  - 05:02–26:47 — FastAPI philosophy, request lifecycle and ASGI/WSGI comparison.
  - 26:48–31:47 — Validation, documentation and ecosystem integration.
  - 31:47–42:03 — Installation, first application, Uvicorn and interactive docs.

### Official documentation

- [FastAPI — First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [FastAPI — Features](https://fastapi.tiangolo.com/features/)
- [FastAPI — Concurrency and async/await](https://fastapi.tiangolo.com/async/)
- [FastAPI — FastAPI CLI](https://fastapi.tiangolo.com/fastapi-cli/)
- [Starlette — Introduction](https://www.starlette.io/)
- [Pydantic — Models](https://docs.pydantic.dev/latest/concepts/models/)
- [ASGI — Main Specification](https://asgi.readthedocs.io/en/latest/specs/main.html)
- [Uvicorn — Deployment](https://www.uvicorn.org/deployment/)

### Related learning notes

- [API Fundamentals](../../01-api-fundamentals/README.md)
- [HTTP Fundamentals](../../02-http-fundamentals/README.md)
- [REST API Fundamentals](../../03-rest-api-fundamentals/README.md)

