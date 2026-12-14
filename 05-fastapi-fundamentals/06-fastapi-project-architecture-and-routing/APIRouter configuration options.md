# APIRouter Configuration Options

`prefix`, `tags`, `responses`, and `dependencies` are APIRouter configuration options, not path operators.

## 1. prefix - Where should the routes start?

A `prefix` adds a common starting path to every endpoint inside a router.

**Remember:** `prefix` affects the URL

```python 
router = APIRouter(prefix="/todos")

@router.get("/")
def get_todos():
    return {"message": "All todos"}

@router.post("/")
def create_todo():
    return {"message": "Todo created"}
```

The resulting paths are `/todos/` for both endpoints. The HTTP methods distinguish what each endpoint does.
    
## 2. tags - How should routes be grouped in Swagger UI?

`tags` organize the API endpoints in the documentation. In Swagger UI, these endpoints appear under a group.

**Remember:** `tags` organize documentation. They do not change the URL or control access.

```python
router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)
```

### 3. responses - What responses should be documented?

`responses` documents common possible responses in OpenAPI/Swagger. For example, you can document that a Todo endpoint may return a 404 error. 

**Remember:** `responses` documents a response; it does not automatically generate the error. Your endpoint must still implement that behaviour.

```python 
router = APIRouter(
    prefix="/todos",
    tags=["Todos"],
    reponses={
        404:{"description": "Todo not found"}
    }
)
```

### 4. dependencies - What should run before accessing the routes?

A dependency is a function FastAPI runs as part of handling a request. For example, `require_login` is a dependency function, checks whether the request is authenticated. Every request to this router runs that dependency. Without valid authentication, the dependency can reject the request.

When you add it to the router, FastAPI applies that dependency to every route in that router. If the dependency raises an exception (for example, an HTTP 401 error), the request is rejected.

**Remember:** dependencies apply shared checks or logic to the router's endpoints.

```python
from fastapi import APIRouter, Depends
from app.auth import require_login  # Your authentication dependency

router = APIRouter(
    prefix="/todos",
    tags=["Todos"],
    dependencies=[Depends(require_login)]
)
```

The import above assumes that you have implemented `require_login` in `app/auth.py`. The dependency must contain the actual authentication check; adding `Depends()` alone does not provide authentication.

## Quick comparison

| Option | Simple meaning | Changes URL? |
|---|---|---|
| prefix | Common URL starting path | Yes |
| tags | Group endpoints in Swagger | No |
| responses | Document common response codes | No|
| dependencies | Run shared logic/checks | No 


## Putting everything together

This example assumes that `require_login` is implemented in `app/auth.py` and checks authentication.

```python
from fastapi import APIRouter, Depends
from app.auth import require_login

router = APIRouter(
    prefix="/todos",
    tags=["Todos"],
    responses={
        404: {"description": "Todo not found"}
    },
    dependencies=[Depends(require_login)]
)

@router.get("/")
def get_todos():
    return {"message": "All todos"}

@router.post("/")
def create_todo():
    return {"message": "Todo created"}
```

One router, four configuration options, two endpoints.

The mental model:
- `prefix` → Where does the URL start?
- `tags` → How are the endpoints grouped in the documentation?
- `responses` → What possible responses are documented?
- `dependencies` → What shared checks or shared logic run for these endpoints?
