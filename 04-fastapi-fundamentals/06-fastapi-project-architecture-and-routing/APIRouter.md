
# Feature-based routing: Organize endpoints around business features

`APIRouter` is not another FastAPI application.

It does not create a separate server, an independent application instance, or an isolated API. It is a way to define related path operations separately and include them in the main FastAPI application.

When we call `app.include_router()`, the router's path operations become part of the main application's API and OpenAPI documentation.

In other words:

**`APIRouter` is not just a way to split a long Python file into smaller files. It allows us to organize an API around business features, apply common configuration to groups of endpoints, and compose those groups into one application.**

### A. Method-based routing vs feature-based routing

There are two ways to think about organizing routes.

**1. Method-based organization**

We could create separate routers for each HTTP method:

```text
routers/
├── get_router.py
├── post_router.py
├── put_router.py
└── delete_router.py
```

This groups endpoints according to what HTTP method they use.

However, it creates a problem as the application grows. The GET, POST, PUT and DELETE operations for one business feature end up scattered across multiple files.

For example, finding all operations related to Todos would require checking several routers.

**2. Feature-based organization (recommended)**

Instead, group endpoints according to the business feature or resource they represent:

```text
app/
├── main.py
└── routers/
    ├── __init__.py
    ├── todo_router.py
    └── user_router.py
```

Each router contains all the relevant operations for its feature.

For example:

| Router | Operations |
|---|---|
| `todo_router.py` | GET, POST, PUT, PATCH, DELETE Todos |
| `user_router.py` | Register, sign in, get user details, update user |
| `product_router.py` | Create, retrieve, update and delete Products |

This makes the code easier to navigate because related business logic is grouped together.

### B. Example: Todo and User routers

**Todo router**

```python
# app/routers/todo_router.py

from fastapi import APIRouter

todo_router = APIRouter(
    prefix="/todo",
    tags=["Todo"]
)


@todo_router.get("/")
def get_todos():
    return {"message": "Get all todos"}


@todo_router.post("/create")
def create_todo():
    return {"message": "Create a todo"}


@todo_router.put("/{todo_id}")
def update_todo(todo_id: int):
    return {"message": f"Update todo {todo_id}"}


@todo_router.delete("/{todo_id}")
def delete_todo(todo_id: int):
    return {"message": f"Delete todo {todo_id}"}
```

**User router**

```python
# app/routers/user_router.py

from fastapi import APIRouter

user_router = APIRouter(
    prefix="/user",
    tags=["User"]
)


@user_router.post("/sign-up")
def sign_up():
    return {"message": "User signed up"}


@user_router.post("/sign-in")
def sign_in():
    return {"message": "User signed in"}
```

These are simplified examples. Real sign-up and sign-in endpoints should accept and validate the required user credentials and data.

Notice that each router has its own prefix and tag, while all HTTP methods belonging to that feature remain together.

### C. Exporting routers through `__init__.py`

The `__init__.py` file allows the router directory to be used as a Python package.

We can expose the routers from one place:

```python
# app/routers/__init__.py

from .todo_router import todo_router
from .user_router import user_router

__all__ = ["todo_router", "user_router"]
```

`__all__` is a Python convention that defines what gets exposed by a wildcard import (`from package import *`). It is not a FastAPI feature and is not required when importing the routers explicitly.

### D. Registering routers in the main application

The main application imports the routers and includes them:

```python
# app/main.py

from fastapi import FastAPI
from app.routers import todo_router, user_router

app = FastAPI(
    title="Todo Management API",
    version="1.0.0"
)

routers = [todo_router, user_router]

for router in routers:
    app.include_router(router, prefix="/api")
```

The `for` loop avoids repeating the same registration statement for every router.

As more features are added, we can create additional routers and add them to the list.

#### E. How the final endpoint URL is constructed

The final path is formed by combining:

1. The prefix passed to `app.include_router()`.
2. The prefix defined inside `APIRouter`.
3. The path defined on the endpoint decorator.

For example:

```python
app.include_router(todo_router, prefix="/api")
```

The Todo router has:

```python
prefix="/todo"
```

And the endpoint has:

```python
@todo_router.post("/create")
```

Therefore, the final endpoint is:

```text
POST /api/todo/create
```

Similarly, the user endpoint becomes:

```text
POST /api/user/sign-in
```

The same router can therefore have its own feature prefix while the main application provides a common API prefix.

See Section 4 for more details about route prefixes and API versioning.

### F. Applying common configuration to a router

An important advantage of `APIRouter` is that common configuration can be applied to a whole group of endpoints.

For example:

```python
from fastapi import APIRouter, Depends

router = APIRouter(
    prefix="/todos",
    tags=["Todos"],
    dependencies=[Depends(get_current_user)]
)
```

These settings have different responsibilities:

| Configuration | Purpose |
|---|---|
| `prefix` | Adds a common path prefix to every route. |
| `tags` | Groups the endpoints in Swagger UI / OpenAPI documentation. |
| `dependencies` | Executes shared dependencies for the router's endpoints. |
| `responses` | Defines common response documentation. |

Router-level dependencies are particularly useful when a whole group of endpoints requires authentication.

One important distinction: a dependency placed in the router's `dependencies` list is executed, but its returned value is not automatically passed into the endpoint function. If an endpoint needs the current user object, inject that dependency as a parameter too.

### Key takeaway

`APIRouter` helps us:

- Organize endpoints around business features rather than HTTP methods.
- Keep related operations together in separate modules.
- Apply common prefixes, tags, dependencies and response documentation.
- Register multiple routers into one main FastAPI application.
- Make the codebase easier to maintain as the API grows.

**Think of `main.py` as the application composition point and each feature router as a group of related API operations.**

---

### Reference

- [Yash Jain - APIRouter Explanation](https://youtu.be/9jCcV53Xcc0?si=GZGkW32AzNDgux8f)
- [FastAPI Bigger Applications - Multiple Files](https://fastapi.tiangolo.com/tutorial/bigger-applications/?utm_source=chatgpt.com#an-example-file-structure)
