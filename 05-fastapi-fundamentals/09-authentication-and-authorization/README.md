# Authentication and Authorization in FastAPI

> [!NOTE]
> 
> **Sources:** Tech With Tim - [FastAPI Photo/Video Sharing project](https://github.com/techwithtim/FastAPIPhotoVideoSharing) · Dave Ebbelaar - [FastAPI tutorial](https://github.com/daveebbelaar/fastapi-tutorial) (simple Bearer token example).
>
> **Purpose:** Understand how a FastAPI application authenticates users with bearer tokens and JWTs, how dependencies provide the current user to protected endpoints, and how authorization checks prevent users from changing resources they do not own.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals)

## 1. Authentication vs authorization

These are related, but different.

| Concept | Question | Example |
|---|---|---|
| Authentication | Who are you? | Verify credentials and identify the logged-in user. |
| Authorization | What are you allowed to do? | Check whether the user owns the post they are trying to delete. |

A user can be authenticated and still be forbidden from accessing a particular resource.

## 2. What is a bearer token?

A bearer token is a credential sent by the client in the HTTP `Authorization` header.

```http
Authorization: Bearer <access_token>
```

The word *bearer* means the client possessing the token can present it to the API. Therefore, tokens must be protected like credentials.

Dave Ebbelaar's written tutorial also demonstrates a simple static Bearer token using FastAPI's `HTTPBearer` dependency. That example is a basic token check; it is not a JWT implementation and should not be treated as a complete production authentication system.

## 3. What is a JWT?

JWT stands for JSON Web Token 

> [!NOTE]
> JWT is a compact token sent by clients to prove they are authenticated. Tokens are signed with a secret key, so the server can verify they haven't been tampered with. No server-side session storage is needed - everything needed to verify is inside the token.

### How does JWT work?
``` text
User logs in with credentials -> Server verifies login and generates a JWT token -> Client includes this token in the Authorization header for future requests -> Server checks token validity before responding.
```
This pattern makes scalable and stateless authentication possible.

A signed JWT is commonly represented as three Base64URL-encoded segments separated by dots:

```text
header.payload.signature
```

- **Header:** identifies token metadata, including the signing algorithm.
- **Payload:** contains claims such as subject and expiration.
- **Signature:** allows the receiver to verify that the token has not been modified and was signed with the expected key.

A signed JWT is not automatically encrypted. Its payload can generally be decoded by anyone who has the token. Do not put passwords or secrets in the payload.

![JWT authentication and resource ownership flow](../assets/09-authentication-and-authorization/01-jwt-auth-and-ownership.svg)

## 4. FastAPI Users in the Tech With Tim project

The Photo/Video Sharing project uses the `fastapi-users` library for registration, authentication and user-management routes.

It defines a user model in `app/db.py`:

```python
class User(SQLAlchemyUserTableUUID, Base):
    posts = relationship("Post", back_populates="user")
```

This combines the library's UUID-based user table with the application's SQLAlchemy declarative base.

In `app/users.py`, the project defines a user manager:

```python
class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    ...
```

The user manager can customise actions such as after-registration and password-reset callbacks.

## 5. Configure JWT authentication

The project combines a transport, a JWT strategy and an authentication backend.

```python
bearer_transport = BearerTransport(
    tokenUrl="auth/jwt/login"
)

def get_jwt_strategy():
    return JWTStrategy(
        secret=SECRET,
        lifetime_seconds=3600
    )

auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy
)
```

Conceptually:

- `BearerTransport` defines how the access token is sent.
- `JWTStrategy` defines how JWT tokens are created and verified.
- `AuthenticationBackend` combines the transport and strategy.

The project then creates the FastAPI Users instance and a dependency representing an active authenticated user.

## 6. Include authentication and user-management routers

The Tech With Tim application registers library-provided routes:

```python
app.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["auth"]
)

app.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["auth"]
)

app.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["users"]
)
```

The source also includes reset-password and email-verification routers.

This saves you from manually writing every registration, login and user-management endpoint. You still need to understand the generated routes, configure secrets, select a database adapter and enforce application-specific permissions.

## 7. Protect endpoints with Depends()

The project defines:

```python
current_active_user = fastapi_users.current_user(active=True)
```

Then an endpoint declares:

```python
@app.get("/feed")
async def get_feed(
    user: User = Depends(current_active_user)
):
    ...
```

FastAPI evaluates the dependency before the endpoint logic. If the request does not contain valid credentials or the user is not active, the protected endpoint is not allowed to proceed.

The same pattern is used on the upload and delete endpoints.

## 8. The client sends the token

The Streamlit frontend stores the token in its session state:

```python
if 'token' not in st.session_state:
    st.session_state.token = None

def get_headers():
    if st.session_state.token:
        return {
            "Authorization": f"Bearer {st.session_state.token}"
        }
    return {}
```

After login, the frontend extracts the access token from the response and uses `get_headers()` for protected requests.

The login request uses form data:

```python
login_data = {
    "username": email,
    "password": password
}

response = requests.post(
    "http://localhost:8000/auth/jwt/login",
    data=login_data
)
```

In this project, the client uses the returned bearer token when calling endpoints such as `/feed`, `/upload` and `/posts/{post_id}`.

## 9. Authorization: resource ownership

Protecting an endpoint only proves that the user is logged in. It does not prove that the user owns every resource.

The project's delete endpoint checks:

```python
if post.user_id != user.id:
    raise HTTPException(
        status_code=403,
        detail="You don't have permission to delete this post"
    )
```

The process is:

1. Validate the incoming post ID.
2. Retrieve the post from the database.
3. Return 404 if it does not exist.
4. Compare the post's owner ID with the authenticated user's ID.
5. Return 403 if the user does not own the post.
6. Delete and commit only when the ownership check passes.

This is resource-level authorization.

The frontend also hides the delete button for posts that are not owned by the user. That improves the user experience, but it is not a security control by itself. The backend ownership check is essential because clients can send requests without using the frontend interface.

## 10. HTTP status codes in authentication and authorization

| Status | Meaning | Example |
|---:|---|---|
| 401 | Unauthenticated or invalid credentials | Missing or invalid bearer token |
| 403 | Authenticated, but action is forbidden | User tries to delete another user's post |
| 404 | Resource does not exist | Post ID is not found |

Avoid returning 403 for every failure. Use the status code that accurately describes the failure.

## 11. Security issues found in the source repository

The source is a tutorial implementation, not a production security blueprint.

### Hard-coded JWT secret

The project's `app/users.py` defines the secret in source code. Secrets should be loaded from environment variables or a dedicated secret manager. If an actual signing secret has been committed to a public repository, rotate it.

### Environment file in the repository tree

The current GitHub tree includes a `.env` file, and the shown `.gitignore` does not exclude it. Do not copy secret values into README files. Add `.env` to `.gitignore`; if real credentials were committed, rotate them and clean up the repository history as appropriate.

### FastAPI Users maintenance status

The FastAPI Users documentation currently describes the project as being in maintenance mode: security updates and dependency maintenance continue, but new features are not planned. It is useful for understanding the tutorial, but evaluate the current project status before choosing it for a new long-lived system.

### Delete endpoint exception handling

The project's delete endpoint raises `HTTPException(404)` inside a broad `except Exception` block. Because `HTTPException` is also an exception, the broad handler catches it and converts it into a 500 response. Re-raise `HTTPException` separately or narrow the exception handling.

## 12. Bearer token vs JWT

| Feature | Static Bearer token example | JWT bearer authentication |
|---|---|---|
| Token form | Fixed secret string | Signed structured token |
| Expiration claims | Not built in | Can include an expiry claim |
| User identity | Must be mapped separately | Commonly represented by claims such as subject |
| Validation | Compare presented value | Verify signature and claims |
| Best use | Simple demonstration or tightly controlled service credential | User authentication flows with token lifecycle |

A JWT is commonly transported as a bearer token. These are not competing concepts: Bearer describes how the token is presented; JWT describes a token format.

## 13. Quick revision

- Authentication determines who the caller is.
- Authorization determines which resources and actions the caller may access.
- A bearer token is sent in the `Authorization` header.
- JWTs contain a header, payload and signature; a signed JWT is not necessarily encrypted.
- FastAPI Users provides user-management and authentication route helpers.
- `Depends(current_active_user)` injects the verified active user into a protected endpoint.
- Resource ownership must be checked on the backend.
- Never hard-code production secrets or commit real credentials.
- A frontend hiding a button does not replace backend authorization.

## References

- [Tech With Tim - FastAPI Photo/Video Sharing repository](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
- [Dave Ebbelaar - FastAPI tutorial repository](https://github.com/daveebbelaar/fastapi-tutorial)
- [FastAPI - OAuth2 with Password and JWT](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)
- [FastAPI Users - Authentication Backends](https://fastapi-users.github.io/fastapi-users/latest/configuration/authentication/backend/)
- [FastAPI Users - Project status](https://fastapi-users.github.io/fastapi-users/latest/)

---

**Previous →** [File Uploads and External Storage](../08-file-uploads-and-external-storage/README.md) | **Next →** [Middleware, CORS and Application Lifespan](../10-middleware-cors-and-lifespan/README.md)
