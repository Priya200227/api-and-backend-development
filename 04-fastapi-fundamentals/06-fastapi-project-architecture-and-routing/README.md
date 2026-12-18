# FastAPI Project Architecture and Routing

> [!NOTE]
> **Sources:** Traversy Media - [FastAPI Crash Course](https://youtu.be/8TMQcRcBnW8?si=c7R9Xlih0G4KLi2T) | [GitHub Repo](https://github.com/bradtraversy/fastapi-issue-tracker) · Dave Ebbelaar -[FastAPI for AI Applications](https://youtu.be/-IaCV5-mlSk?si=-1bHXNyKhleeQIjU) | [GitHub Repo](https://github.com/daveebbelaar/fastapi-tutorial) · NeuralNine - [FastAPI Full Crash Course](https://youtu.be/rvFsGRvj9jo?si=MgpaJaPq5dDlvWE6) (revision of synchronous and asynchronous endpoint concepts).
>
> **Purpose:** Understand how a FastAPI application is split into modules, how `APIRouter` composes routes, why request and response schemas are separate, and how a small API can be organised so it remains understandable as it grows.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/04-fastapi-fundamentals)

## 1. Why project structure matters

A first FastAPI exercise can place the application instance and every endpoint in one `main.py` file. That is fine for a small example, but a larger API benefits from separating responsibilities.

The Traversy project separates:

- Application creation and router registration.
- Issue endpoints.
- Pydantic schemas.
- JSON persistence.
- Middleware.

The Dave Ebbelaar example separates:

- The application entry point.
- A parent router.
- Event endpoints.
- A small request script.

Both demonstrate the same architectural idea: **the main application composes smaller components instead of owning every implementation detail.**

## 2. Project structures from the two references

### A. Traversy Media - Issue Tracker

This is the project structure represented in the repository. The `data/` directory is created at runtime and ignored by Git.

```text
fastapi-issue-tracker/
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── app/
│   ├── __init__.py
│   ├── schemas.py
│   ├── storage.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── issues.py
│   └── middleware/
│       └── timing.py
├── data/                   # Runtime-created, gitignored
│   └── issues.json
└── docs/
    ├── crash_course.md
    └── crash_course_excalidraw.png
```

| File | Responsibility |
|---|---|
| `main.py` | Creates the FastAPI app, registers middleware and includes routers. |
| `app/routes/issues.py` | Implements issue CRUD endpoints. |
| `app/schemas.py` | Defines request, update and output Pydantic models. |
| `app/storage.py` | Loads and saves the JSON data file. |
| `app/middleware/timing.py` | Adds a request-duration response header. |
| `data/issues.json` | Stores issue records between application restarts. |
| `requirements.txt` | Lists Python dependencies. |

### B. Dave Ebbelaar - AI event API

```text
fastapi-tutorial/
├── app/
│   ├── main.py
│   ├── router.py
│   ├── endpoint.py
│   └── request.py
├── pyproject.toml
└── uv.lock
```

| File | Responsibility |
|---|---|
| `app/main.py` | Creates the app and includes the parent router. |
| `app/router.py` | Includes the endpoint router under the `/events` prefix. |
| `app/endpoint.py` | Defines the event schema and POST handler. |
| `app/request.py` | Sends a sample HTTP request to test the endpoint. |
| `pyproject.toml` | Declares project metadata and dependencies. |

## 3. What is APIRouter?

`APIRouter` lets you define a group of related path operations separately from the main FastAPI application. The detailed information [APIRouter](./APIRouter.md)

Example from the Traversy project:

```python
from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1/issues",
    tags=["Issues"]
)
```

- `prefix` is added before every path registered on this router.
- `tags` groups those operations together in the generated API documentation.
- The router can be included in the application using `app.include_router()`.

For a detailed explanation of [APIRouter configuration options](./APIRouter_configuration_options.md)

### Register the router with the application

```python
from fastapi import FastAPI
from app.routes.issues import router as issues_router

app = FastAPI(
    title="Issue Tracker API",
    version="0.1.0"
)

app.include_router(issues_router)
```

The routes are still part of the same FastAPI application and OpenAPI schema. They are simply defined in another module.

### Nested routers in the Dave Ebbelaar example

Dave's project uses a parent router and an endpoint router:

```python
# app/endpoint.py
from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def handle_event(data: EventSchema):
    ...
```

```python
# app/router.py
from fastapi import APIRouter
import endpoint

router = APIRouter()
router.include_router(
    endpoint.router,
    prefix="/events",
    tags=["events"]
)
```

```python
# app/main.py
from fastapi import FastAPI
from router import router as process_router

app = FastAPI()
app.include_router(process_router)
```

The composed endpoint path is `/events/`. The router prefix and endpoint path combine to form the final path.

> [!NOTE]
> The Dave tutorial runs Uvicorn from its `app` directory, so its imports are written for that execution context. In a larger package, prefer consistent package imports and run the application from a predictable project root.

![Modular FastAPI project architecture](../assets/06-fastapi-project-architecture/01-modular-fastapi-architecture.svg)

## 4. Route prefixes and API versioning

Traversy's router uses:

```python
router = APIRouter(
    prefix="/api/v1/issues",
    tags=["Issues"]
)
```

The `v1` segment communicates which API version the client is using.

Example routes:

| Method | Final path | Purpose |
|---|---|---|
| GET | `/api/v1/issues` | Get all issues |
| GET | `/api/v1/issues/{issue_id}` | Get one issue |
| POST | `/api/v1/issues` | Create an issue |
| PUT | `/api/v1/issues/{issue_id}` | Update an issue |
| DELETE | `/api/v1/issues/{issue_id}` | Delete an issue |

Versioning becomes useful when an API needs to introduce breaking changes without immediately breaking existing clients. The version prefix alone does not implement a migration policy; the application still needs to maintain compatible contracts.

## 5. Request schemas, update schemas and response schemas

For detailed information [Request_Update_Response_schemas](./Request_Update_Response_schemas.md)

The Traversy project defines three separate Pydantic models.

| Schema | Purpose |
|---|---|
| `IssueCreate` | Defines what the client sends to create an issue. |
| `IssueUpdate` | Defines which fields can be changed. |
| `IssueOut` | Defines the data the API returns. |

A simplified example:

```python
from pydantic import BaseModel, Field
from enum import Enum

class IssuePriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=2000)
    priority: IssuePriority = IssuePriority.medium

class IssueUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=100)
    description: str | None = Field(default=None, min_length=5, max_length=2000)
    priority: IssuePriority | None = None

class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    priority: IssuePriority
    status: str
```

Separating these schemas is useful because an API's input requirements are not necessarily the same as its output contract.

## 6. Response models and status codes

Detailed information on response models [Response Models](./Response_Models.md)

Traversy uses:

```python
@router.post(
    "",
    response_model=IssueOut,
    status_code=201
)
def create_issue(payload: IssueCreate):
    ...
```

A response model tells FastAPI what the endpoint promises to return. FastAPI validates and serializes the returned data and filters fields not included in the response model.

This is also a security boundary: a response model can prevent internal fields, such as a password hash, from being exposed accidentally.

Common status codes in the project:

| Code | Meaning | Example |
|---:|---|---|
| 200 | OK | Successful retrieval or update |
| 201 | Created | New issue created |
| 202 | Accepted | Dave's event endpoint acknowledges receipt for processing |
| 204 | No Content | Successful deletion without a response body |
| 404 | Not Found | Issue ID does not exist |

### Dave's event endpoint and HTTP 202

The Dave example defines an `EventSchema` and returns `202 Accepted`.

```python
class EventSchema(BaseModel):
    event_id: str
    event_type: str
    event_data: dict
```

The sample handler prints the validated event and returns an acknowledgement. It is a starter placeholder: it does not yet call an AI model or run a background job. HTTP 202 is appropriate when a server accepts work for processing, but the sample should not be mistaken for a completed AI pipeline.

## 7. UUIDs for resource identifiers

Traversy creates issue IDs with:

```python
import uuid

issue_id = str(uuid.uuid4())
```

A UUID is a 128-bit identifier commonly represented as a string. It avoids the need to maintain a simple sequential counter in the application.

UUIDs are identifiers, not an authorization system. An endpoint must still check whether the authenticated user can access the resource.

> [!IMPORTANT]
> 
> UUID stands for Universally Unique Identifier. It's a unique ID that identifies a record, object, user, or other resource in an application.
> 
> UUIDs are designed to make collisions extremely unlikely, even when different systems generate IDs independently. These are particularly useful when multiple services or systems need to generate IDs independently.
> 
> Python has a built-in `uuid` module. `uuid4()` generates a UUID using random or pseudo-random values.
> 
> **Note:** UUIDs are identifiers, not security mechanisms. Using UUIDs does not replace authentication or authorization. UUID is simply a way to give a resource a highly collision-resistant unique identifier. It's not a special FastAPI feature. FastAPI can validate and parse the UUID from the URL.

## 8. Storage separation

Traversy moves JSON file operations into `app/storage.py`.

```python
from pathlib import Path
import json

DATA_DIR = Path("data")
DATA_FILE = DATA_DIR / "issues.json"

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            content = file.read()
            if content.strip():
                return json.loads(content)
    return []

def save_data(data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
```

The routes call `load_data()` and `save_data()` rather than knowing how file paths or JSON serialization work.

This is separation of concerns. Later, the storage implementation can be replaced by database operations while keeping the endpoint layer conceptually separate.

> [!WARNING]
> JSON file storage is useful for a small learning exercise. It does not provide database transactions, robust concurrent writes, indexing or relational constraints. Do not use this pattern for a production multi-user application.

## 9. AI application pattern from Dave Ebbelaar

Dave's example shows a generic event-ingestion pattern:

1. A caller sends an event to the API.
2. FastAPI validates the request using a Pydantic schema.
3. Endpoint logic receives a typed Python object.
4. The application can pass the event to an AI/LLM service or another processing component.
5. The API returns a response.

The repository's current sample stops at validation, printing the event and returning an acknowledgement. The AI processing step is an extension point, not an implementation already present in the code.

## 10. Code-review observations

- Traversy's project includes a timing middleware and CORS configuration; these are examined in the dedicated middleware chapter.
- The Traversy repository's checked-in source contains the issue routes, schemas, storage and timing middleware. Authentication examples in its course notes are supplementary snippets, not a complete checked-in authentication module.
- Dave's `dependencies=[]` on the event route is empty and unnecessary.
- Dave's endpoint manually serializes a dictionary with `json.dumps` and returns a raw `Response`. Returning a dictionary or using `JSONResponse` is clearer when the intended content type is JSON.
- Keep the API entry point small. Add new routers rather than continuously expanding `main.py`.

## 11. Quick revision

- `APIRouter` groups related path operations into a separate module.
- `include_router()` connects routers to the main application or another router.
- `prefix` composes the final route path; `tags` groups operations in API docs.
- Request, update and response schemas serve different purposes.
- `response_model` validates, serializes, and filters endpoint output.
- UUIDs provide unique identifiers but do not replace authorization checks.
- Storage logic should be separated from endpoint logic.
- A modular structure makes it easier to add database, authentication and AI-service modules later.

## References

- [FastAPI APIRouter class](https://fastapi.tiangolo.com/reference/apirouter/#fastapi.APIRouter.put--example)
- [FastAPI - Bigger Applications / Multiple Files](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [FastAPI - Response Models](https://fastapi.tiangolo.com/tutorial/response-model/)
- [FastAPI - Path Operation Configuration](https://fastapi.tiangolo.com/tutorial/path-operation-configuration/)
- [FastAPI- APIRouter](https://medium.com/algomart/fastapi-apirouter-explained-how-to-organize-routes-the-right-way-c6f7e9e9e5e0)
- [FastAPI APIRouter - Vizlearn](https://vizlearn.in/fastapi/apirouter.html)
---

**Previous →** [PUT and DELETE in FastAPI](../05-put-and-delete-in-fastapi/README.md) | **Next →** [Database Integration with SQLAlchemy ORM](../07-database-integration-with-sqlalchemy-orm/README.md)
