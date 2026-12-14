## APIRouter Configuration Options

Prefix, Tags, Responses, Dependencies are APIRouter configuration options, not path operators.

#### 1. prefix - Where should the routes start?
A `prefix` adds a common starting path to every endpoint inside a router.

**Remember:** prefix affects the URL

```http
router = APIRouter(prefix="/todos")

@router.get("/")
def get_todos():
    return {"message": "All todos"}

@router.post("/")
def create_todo():
    return {"message": "Todo created"}
```

    
#### 2. tags - How should routes be grouped in Swagger UI?
`tags` organize the API endpoints in the documentation. In Swagger UI, these endpoints appear under a group.

**Remember:** tags organize documentation. They do not change the URL or control access.

#### 3. responses - What responses should be documented?
`responses` only documents the response in OpenAPI/Swagger. It does not automatically generate a 404 error. The endpoint must implement that behaviour.

#### 4. dependencies - What should run before accessing the routes?
`require_login` is a dependency function that checks whether the request is authenticated. Every request to this router runs that dependency. Without valid authentication, the dependency can reject the request.

**Remember:** dependencies apply shared checks or logic to the router's endpoints.

|---|---|---|
| Option | Simple meaning | Changes URL? |
| prefix | Common URL starting path | Yes |
| tags | Group endpoints in Swagger | No |
| responses | Document common response codes | No|
| dependencies | Run shared logic/checks | No 


