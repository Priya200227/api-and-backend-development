# JWT Authentication & Authorization

> [!NOTE]
> **Purpose:** Understand how applications identify users, maintain login state, issue and verify tokens, and decide which resources an authenticated user may access. These notes combine the supplied video transcripts with official FastAPI, IETF and OWASP guidance.
>
> **Learning focus:** Backend authentication concepts and their practical implementation with FastAPI and Python. This is a learning guide, not a copy-paste production security system.

[← Back to Authentication and Authorization](./README.md) | [← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals)

---

## 1. The big picture: authentication is not authorization

These two questions are related, but they are not the same.

| Concept | Question | Example |
|---|---|---|
| **Authentication** | Who are you? | Verify a user's credentials and establish their identity. |
| **Authorization** | What are you allowed to do? | Check whether that user can read a report, update a patient, or delete a post. |

Example: Priya successfully logs in. The API now knows which user is making the request. That does **not** mean Priya can delete every post in the application. The backend must still check the relevant permission or ownership rule.

**Mental model:** Authentication establishes identity. Authorization evaluates access.

![Authentication and authorization decision flow](./assets/04-authorization-checks.svg)

## 2. Credentials and password storage

### 2.1 What happens when a user signs up?

A typical password-based registration flow is:

1. The client sends registration details over HTTPS.
2. The backend validates the input and checks whether the account can be created.
3. The backend hashes the password using a password-hashing algorithm.
4. The backend stores the password hash, not the original password.
5. The backend returns an appropriate public user response. It must not return the password or password hash.

### 2.2 Hashing is not encryption

- **Encryption** is designed to be reversible when the correct key is available.
- **Password hashing** is designed to be one-way. During login, the submitted password is checked against the stored hash; the backend does not decrypt the hash.

Use a password-hashing function intended for passwords, such as **Argon2id**. Password hash implementations use a unique salt and configurable work factors so that large-scale guessing is more expensive. Do not store plaintext passwords, and do not use a fast general-purpose hash such as plain SHA-256 for password storage.

FastAPI's current tutorial demonstrates `pwdlib` with Argon2:

```bash
pip install "pwdlib[argon2]"
```

```python
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

# Registration: store this result in the database.
hashed_password = password_hash.hash(plain_password)

# Login: compare the submitted password with the stored hash.
password_is_valid = password_hash.verify(
    submitted_password,
    user.hashed_password,
)
```

Never log passwords. Return a generic login error such as `Incorrect username or password`; avoid revealing whether the username exists.

### 2.3 Multi-factor authentication (MFA)

MFA combines two or more different factor types to make account access harder to steal. The common factor categories are:

- **Something you know:** password or PIN.
- **Something you have:** authenticator app, hardware security key or registered device.
- **Something you are:** a biometric characteristic, such as a fingerprint.

Two passwords are still one factor category. MFA is valuable because stealing a password alone should not be enough to complete login.

## 3. HTTP is stateless: why do sessions and tokens exist?

HTTP does not automatically remember that two requests came from the same logged-in user. Every request needs a way to carry or recover the caller's identity.

Two common approaches are:

- **Stateful session authentication:** the server stores the session state and the client carries a session identifier.
- **Stateless token validation:** the client carries a signed token that the server can validate without looking up a server-side session record on every request.

### 3.1 Session-based authentication

After successful login, the server creates a random session ID and stores a mapping in a server-side store, such as a database or Redis:

```text
session ID  ->  user ID, expiry, login state, other session data
```

The server sends the session ID to the browser, commonly in a cookie. On later requests, the browser sends the cookie and the server looks up the session ID to recover the session.

![Session-based and JWT authentication comparison](./assets/01-session-vs-jwt.svg)

**Advantages**

- Central control over active sessions.
- A session can usually be revoked immediately by deleting or invalidating its server-side record.
- The browser only needs to carry an opaque session ID; session details remain on the server.

**Trade-offs**

- The application needs a shared session store when it runs on multiple instances.
- Session lookups and store availability become part of request processing.
- Session lifecycle, expiry, cleanup and replication need to be managed.

A server restart does not necessarily destroy sessions: that depends on whether the session state was stored in volatile process memory or a persistent/shared store such as Redis or a database.

### 3.2 What is a cookie?

A cookie is a browser-managed key/value mechanism. A server can set a cookie, and the browser can automatically send it on later matching requests. A cookie is **not** an authentication strategy by itself. It can carry a session ID, an access token, or other application data.

For cookies used to carry session credentials, understand these attributes:

| Attribute | Purpose |
|---|---|
| `HttpOnly` | Prevents JavaScript from reading the cookie through browser scripting APIs. It reduces token theft through some XSS scenarios, but does not stop an injected script from sending requests as the user. |
| `Secure` | Restricts the cookie to secure HTTPS connections. |
| `SameSite` | Controls when the browser sends the cookie with cross-site requests; it is a useful CSRF defence layer. |
| `Path` / `Domain` | Restrict where the browser sends the cookie. Use the narrowest scope needed. |

Cookies are automatically attached by browsers, which creates CSRF considerations. `SameSite` is defence in depth, not a universal replacement for CSRF tokens and origin checks. If a browser application stores bearer credentials in cookies, design CSRF protection deliberately.

### 3.3 Stateful vs stateless is not the same as cookie vs header

These are separate decisions:

- A cookie is one way for a browser to store and send a value.
- An `Authorization` header is another way to send a credential.
- A server-side session is one way to maintain login state.
- A JWT is a token format that can be used in a stateless validation design.

A session ID can be carried in a cookie. A JWT can also be carried in a cookie. Do not assume that every cookie means session authentication or that every JWT must be stored in browser local storage.

### 3.4 Other common authentication approaches

| Approach | Basic idea | Typical consideration |
|---|---|---|
| Username + password | User proves knowledge of a secret. | Passwords need secure hashing, rate limiting and ideally MFA. |
| API key | Client presents a key issued to an application or integration. | Treat it as a secret; scope, rotate and revoke it. It is not a user login system by itself. |
| HTTP Basic | Client sends a username/password credential on each request (Base64-encoded). | Base64 is not encryption; use only over HTTPS and prefer stronger application-specific patterns where appropriate. |
| Session cookie | Browser automatically sends a session ID; server looks up state. | Configure cookie attributes and CSRF protections. |
| OAuth2/OIDC | Delegated access and, with OIDC, user identity. | Use an appropriate modern grant/flow for the client type. |

## 4. What is a token? What is a bearer token?

A **token** is a credential presented by a client to access a protected resource. An access token may be an opaque random string or a structured token such as a JWT.

A **bearer token** is a token that grants access to whoever possesses it and presents it successfully. The common HTTP representation is:

```http
Authorization: Bearer <access_token>
```

The word `Bearer` describes how the credential is presented. It does not tell us what format the token uses.

Treat a bearer token like a password: anyone who steals a valid token may be able to use it. Send it only over HTTPS, do not place it in URLs, and do not expose it in logs, screenshots, analytics, or error messages.

## 5. What is a JWT?

**JWT** stands for **JSON Web Token**. It is a compact, URL-safe format for representing claims (statements about a subject) between parties.

A common signed JWT has three Base64URL-encoded parts separated by dots:

```text
HEADER.PAYLOAD.SIGNATURE
```

![JWT structure and verification](./assets/02-jwt-structure-and-validation.svg)

### 5.1 Header

The header contains token metadata. For a typical signed JWT, it includes:

```json
{
  "typ": "JWT",
  "alg": "HS256"
}
```

- `typ` indicates the token type.
- `alg` identifies the signing algorithm.

The server must configure which algorithms it accepts. Do not blindly trust the algorithm named by an incoming token.

### 5.2 Payload

The payload contains **claims**. A minimal example could look like:

```json
{
  "sub": "user-123",
  "iss": "https://auth.example.com",
  "aud": "patient-api",
  "iat": 1797440000,
  "exp": 1797440900
}
```

Common registered claims:

| Claim | Meaning | Why it matters |
|---|---|---|
| `sub` | Subject | Identifies the user or principal the token is about. |
| `iss` | Issuer | Identifies who issued the token. |
| `aud` | Audience | Identifies the intended recipient/API. |
| `exp` | Expiration time | The token must not be accepted at or after this time. |
| `nbf` | Not before | The token must not be accepted before this time. |
| `iat` | Issued at | Indicates when the token was created. |
| `jti` | JWT ID | A unique token identifier, useful in some revocation designs. |

Claims such as `role` or `scope` may also appear, depending on the application's design. A role claim is not a replacement for checking resource ownership or current permissions when those can change.

### 5.3 Signature

The signature is produced using the encoded header, encoded payload and a key, according to the chosen signing algorithm. When the server verifies the signature successfully, it can establish that the signed content has not been altered and was signed by a party that controls the expected key.

### 5.4 Critical correction: a signed JWT is not encrypted

A normal signed JWT (a JWS) is **encoded and signed, not encrypted**. Base64URL is an encoding, not secrecy. Anyone who obtains the token can usually decode and read the header and payload.

Therefore:

- Never put passwords, API secrets, or sensitive private data in a normal JWT payload.
- The signature protects integrity; it does not hide the content.
- JWT has an encrypted form called JWE, but a normal three-part signed JWT is not JWE.

This distinction corrects a recurring misconception in several of the supplied video transcripts, which describe JWT as encrypted. The FastAPI JWT tutorial explicitly states that the token is not encrypted and that its contents can be recovered.

### 5.5 Symmetric vs asymmetric signing

| Type | Example | How signing and verification work |
|---|---|---|
| Symmetric | `HS256` | The same secret key is used to sign and verify. Every verifier that has the secret can also create tokens. |
| Asymmetric | `RS256`, `ES256` | A private key signs. A corresponding public key verifies. The public key can be distributed without giving verifiers the ability to sign. |

Choose algorithms and key management for the system's trust model. Use a strong, randomly generated key, keep private signing material out of source control, restrict accepted algorithms, and plan key rotation. Never use `alg: none` or derive trust decisions from an untrusted header.

## 6. How JWT authentication works

A typical first-party login-and-API flow looks like this:

1. The client sends username/email and password to a login endpoint over HTTPS.
2. The server retrieves the user record and verifies the submitted password against the stored password hash.
3. If credentials are valid, the server creates a signed access token with a subject and expiry (and, where appropriate, issuer and audience claims).
4. The server returns the token to the client.
5. The client sends the token with later protected requests using `Authorization: Bearer <token>`.
6. The API extracts the token, verifies its signature and required claims, and resolves the user identity.
7. The API performs authorization checks before returning data or executing the requested action.

![JWT login and protected request flow](./assets/03-jwt-login-and-request-flow.svg)

The verification step is **not just decoding**. Decoding a JWT only reveals its content. The server must cryptographically verify the signature and validate required claims such as expiry, issuer and audience.

## 7. What does stateless JWT authentication mean?

In the simplest stateless design, an API can validate a signed JWT locally using its configured key and claims. It does not need to retrieve a server-side session record for every request.

That does **not** mean a JWT application never uses a database or Redis. The API may still query the database to:

- Load the current user record or active/disabled state.
- Check roles, permissions or resource ownership.
- Apply account restrictions or tenant membership.
- Check a revocation list or token version.

The accurate statement is: **JWT signature validation can be stateless; the entire application workflow is not automatically stateless.**

## 8. JWT limitations, expiry and revocation

### 8.1 Token theft

A bearer JWT is usable by whoever possesses it until it expires or the server otherwise rejects it. If an attacker steals a valid token, a correct signature does not stop the attacker from replaying it.

### 8.2 Expiration

Use a limited access-token lifetime. The `exp` claim tells the API when the token must stop being accepted. Expiration reduces the time window in which a stolen token can be abused; it does not make token theft harmless.

### 8.3 Revocation

A purely stateless JWT is difficult to revoke before its expiry because the API has no server-side session record to delete. Common approaches include:

- Short-lived access tokens, reducing the exposure window.
- A server-side denylist keyed by token ID (`jti`) until expiry.
- A per-user token version or credential-change timestamp checked by the API.
- A stateful session/refresh-token store, which allows the server to disable a login or refresh-token family.

Adding a database or Redis lookup for revocation introduces server-side state. That can be a reasonable trade-off; statelessness is not automatically the right goal.

### 8.4 Access tokens and refresh tokens

| Token | Main job | Typical use |
|---|---|---|
| Access token | Access a protected API | Sent with API requests; generally short-lived. |
| Refresh token | Obtain a replacement access token | Sent only to the authorization/token endpoint; generally longer-lived and more sensitive. |

A refresh token is not a token to send to every resource endpoint. If refresh tokens are used, protect them carefully, rotate them when exchanged, detect reuse where supported, and provide a server-side revocation mechanism. Not every application needs refresh tokens.

## 9. JWT vs session authentication

| Dimension | Server-side session | Stateless JWT validation |
|---|---|---|
| Where login state lives | Server-side session store | Claims carried in token; signature checked by API |
| What client carries | Opaque session ID, commonly in a cookie | Access token, commonly in an Authorization header or a carefully protected cookie |
| Validation | Look up session ID and session state | Verify signature and claims |
| Immediate logout/revocation | Straightforward: invalidate the session record | Requires extra state/strategy or waiting for token expiry |
| Multiple application instances | Need a shared session store | Instances can verify with shared/managed verification keys; other app checks may still need shared data |
| Common trade-off | Central control with store dependency | Easier local verification with harder revocation and token-theft risks |

Neither approach is universally better. Session-based authentication is often a strong fit for browser applications where central logout and session control matter. Signed access tokens are useful for APIs and distributed systems when their lifecycle and risks are designed carefully. A hybrid design is also possible.

## 10. OAuth 2.0, Bearer tokens, JWT and OpenID Connect

These terms are related, but they are not synonyms.

| Term | What it is | What it answers |
|---|---|---|
| **OAuth 2.0** | An authorization framework | How can a client obtain limited access to a resource on behalf of a user or as itself? |
| **Access token** | A credential issued by an authorization server | What credential can the client present to access an API? |
| **Bearer** | A token presentation method | How is the credential sent to the resource server? |
| **JWT** | A token format | How can claims be represented in a compact signed/encrypted token? |
| **OpenID Connect (OIDC)** | An identity layer built on OAuth 2.0 | How can a client authenticate a user and receive identity claims? |

An OAuth 2.0 access token does **not** have to be a JWT. It can be an opaque token that the resource server validates through an authorization server or introspection mechanism. A JWT is one possible access-token format.

### 10.1 OAuth 2.0 roles

OAuth 2.0 defines four main roles:

| Role | Meaning |
|---|---|
| Resource owner | The user who can grant access to protected resources. |
| Client | The application requesting access on the user's behalf, or under its own identity. |
| Authorization server | Authenticates/obtains authorization as applicable and issues tokens. |
| Resource server | Hosts the API/data and accepts valid access tokens. |

### 10.2 OAuth 2.0 authorization-code flow with PKCE

For user sign-in through an external identity/authorization provider, modern browser and mobile applications commonly use Authorization Code flow with PKCE. At a high level:

1. The client redirects the user to the authorization server.
2. The user authenticates there and approves the requested access.
3. The authorization server redirects back with a short-lived authorization code.
4. The client exchanges the code (and PKCE verifier) for tokens.
5. The client uses the access token to call the resource API.

![OAuth 2.0 authorization code with PKCE and OpenID Connect](./assets/05-oauth2-oidc-pkce-flow.svg)

### 10.3 Why OpenID Connect exists

OAuth 2.0 is primarily about delegated authorization. OIDC adds an identity layer and defines an **ID Token**, usually a JWT, for the client to learn who authenticated the user.

- **ID token:** communicates authentication/identity information to the client.
- **Access token:** is presented to an API/resource server to access protected resources.

Do not assume an ID token is an API access token. They have different purposes and audiences.

### 10.4 Important: OAuth2 Password grant is outdated

Several FastAPI learning tutorials use `OAuth2PasswordRequestForm` and demonstrate a password-based token endpoint. This is useful for understanding how FastAPI dependencies, bearer tokens and JWT validation fit together, and FastAPI's tutorial still presents this teaching flow.

However, the IETF's OAuth 2.0 Security Best Current Practice (RFC 9700, January 2025) says the Resource Owner Password Credentials grant **MUST NOT be used**. It exposes the user's password to the client and does not support modern multi-step authentication well.

Therefore:

- Understand the FastAPI password-flow tutorial as a learning example of a first-party credential-to-token flow.
- Do not choose the OAuth2 password grant for a new production OAuth integration.
- For sign-in through an identity provider, use a suitable OIDC Authorization Code flow with PKCE.
- For machine-to-machine access, evaluate Client Credentials flow.

## 11. FastAPI security components: what each one actually does

FastAPI provides security helpers and dependency injection. It does not automatically build a complete identity system, user database, password policy, token revocation strategy or resource authorization rules for you.

| Component | Responsibility | What it does not do by itself |
|---|---|---|
| `OAuth2PasswordRequestForm` | Reads username/password from form data for the tutorial password flow. | Does not verify credentials or create a token. |
| `OAuth2PasswordBearer` | Extracts a bearer token from the `Authorization` header and describes the security scheme in OpenAPI. | Does not validate the JWT signature, expiry or user. |
| `Depends()` | Runs and injects the result of a dependency. | Is not an authentication protocol. |
| `jwt.encode()` | Creates a signed JWT using the chosen algorithm/key. | Does not store the token or protect client-side storage. |
| `jwt.decode()` | Verifies the signature and configured claims when used with explicit validation parameters. | Does not decide whether the user owns a particular resource. |
| `get_current_user()` | Application dependency that verifies the token and resolves the user. | Must be implemented correctly by the application. |

### 11.1 Install the learning dependencies

```bash
pip install fastapi uvicorn pyjwt "pwdlib[argon2]" python-multipart
```

`python-multipart` is used by FastAPI form-data handling such as `OAuth2PasswordRequestForm`.

### 11.2 Configure keys and token settings

Generate a random secret key rather than copying an example key:

```bash
openssl rand -hex 32
```

Store the value in an environment variable or secret manager. Do not hard-code it or commit it to Git:

```python
import os

JWT_SECRET_KEY = os.environ["JWT_SECRET_KEY"]
JWT_ALGORITHM = "HS256"
JWT_ISSUER = "https://api.example.com"
JWT_AUDIENCE = "patient-api"
ACCESS_TOKEN_MINUTES = 15
```

For an asymmetric algorithm such as RS256, the application would instead manage a private signing key and public verification key. The example below uses HS256 for a simple single-issuer learning setup.

### 11.3 Create and verify a token

This is a focused utility example. It assumes the user has already passed credential verification.

```python
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import jwt
from jwt.exceptions import InvalidTokenError


def create_access_token(user_id: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": user_id,
        "iss": JWT_ISSUER,
        "aud": JWT_AUDIENCE,
        "iat": now,
        "exp": now + timedelta(minutes=ACCESS_TOKEN_MINUTES),
        "jti": str(uuid4()),
    }

    return jwt.encode(
        payload,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM,
    )


def decode_access_token(token: str) -> dict:
    return jwt.decode(
        token,
        JWT_SECRET_KEY,
        algorithms=[JWT_ALGORITHM],
        issuer=JWT_ISSUER,
        audience=JWT_AUDIENCE,
        options={"require": ["sub", "exp", "iat", "iss", "aud"]},
    )
```

The allowed algorithm is configured by the server. Never take the allowed algorithm list directly from the untrusted token header. `exp`, `iss` and `aud` checks ensure the token is in its valid time window and was issued for the expected issuer and API audience.

### 11.4 A focused login endpoint (teaching example)

The next example shows where credential verification and token creation fit. `authenticate_user()` and `get_db()` are application functions you supply.

```python
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

@router.post("/auth/token")
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[AsyncSession, Depends(get_db)],
):
    user = await authenticate_user(
        db, form_data.username, form_data.password
    )
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(str(user.id))
    return {"access_token": access_token, "token_type": "bearer"}
```

`OAuth2PasswordRequestForm` reads form fields named `username` and `password`; this example is not a JSON request body. Because the OAuth2 password grant is deprecated for new OAuth deployments, use it here to understand the tutorial mechanics, not as the default design for a new production OAuth integration.

### 11.5 Extract the bearer token with FastAPI

```python
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)

async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
):
    try:
        payload = decode_access_token(token)
    except InvalidTokenError:
        raise credentials_exception

    user_id = payload.get("sub")
    if not user_id:
        raise credentials_exception

    user = await get_user_by_id(user_id)
    if user is None or not user.is_active:
        raise credentials_exception

    return user
```

`credentials_exception` should be an `HTTPException` with status `401` and a `WWW-Authenticate: Bearer` header. `get_user_by_id()` is an application-specific database function and is intentionally shown as a placeholder.

**Important:** `OAuth2PasswordBearer` extracts the bearer value. The call to `decode_access_token()` is where this example performs cryptographic and claim validation. The database lookup then checks that the subject still maps to an active user.

### 11.6 Protect a route

```python
from fastapi import Depends, FastAPI

app = FastAPI()

@app.get("/users/me")
async def read_current_user(
    current_user = Depends(get_current_user),
):
    return current_user
```

The dependency runs before the endpoint body. If token verification or user resolution fails, the endpoint does not continue.

## 12. Authorization after authentication

Once `get_current_user()` returns a user, the endpoint must still decide whether that user is allowed to perform the action.

### 12.1 Role-Based Access Control (RBAC)

RBAC assigns users roles, and roles are associated with permissions.

| Role | Example permissions |
|---|---|
| Viewer | Read records |
| Editor | Read and update records |
| Admin | Manage users and application-wide settings |

A role dependency can enforce a broad rule:

```python
from fastapi import Depends, HTTPException, status

async def require_admin(current_user = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions",
        )
    return current_user
```

### 12.2 Resource ownership

Roles are not enough for every rule. A normal user may be allowed to delete **their own** post but not another user's post.

```python
@app.delete("/posts/{post_id}")
async def delete_post(
    post_id: str,
    current_user = Depends(get_current_user),
):
    post = await get_post_by_id(post_id)

    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You cannot delete this post")

    await delete_post_from_database(post)
    return {"message": "Post deleted"}
```

The frontend may hide a Delete button for posts the user does not own, but that is only a user-interface improvement. The backend must enforce ownership because clients can send HTTP requests directly.

### 12.3 OAuth2 scopes

A scope is a named permission associated with an access token, such as:

- `patients:read`
- `patients:write`
- `reports:read`

Scopes are useful when a client should receive only a limited set of API permissions. FastAPI supports declaring and checking OAuth2 scopes with `Security` and `SecurityScopes`. Scopes do not replace record-level ownership checks.

### 12.4 401 vs 403 vs 404

| Status | Meaning | Example |
|---:|---|---|
| `401 Unauthorized` | The request lacks valid authentication credentials. | Missing, malformed, expired or invalid token. |
| `403 Forbidden` | The caller is authenticated but is not allowed to perform the action. | User tries to delete another user's post. |
| `404 Not Found` | The requested resource does not exist, or the API intentionally does not reveal its existence. | Unknown post ID. |

## 13. Security checklist

- [ ] Use HTTPS for login requests and every request carrying credentials or bearer tokens.
- [ ] Store password hashes, not plaintext passwords; use a password-hashing algorithm such as Argon2id.
- [ ] Use generic login failure messages and rate-limit login attempts.
- [ ] Generate strong random signing keys; store them outside source control.
- [ ] Restrict accepted JWT algorithms in server configuration.
- [ ] Validate signature, expiry and the expected issuer/audience; require the claims the application relies on.
- [ ] Keep JWT payloads small and free of secrets or sensitive personal information.
- [ ] Use short-lived access tokens and design refresh-token rotation/revocation if refresh tokens are needed.
- [ ] Treat access and refresh tokens as secrets; never place them in URLs or logs.
- [ ] For browser apps, do not casually store authentication tokens in `localStorage` or `sessionStorage`; JavaScript running in the origin can read them. Consider a Backend-for-Frontend or carefully configured `HttpOnly; Secure; SameSite` cookies with CSRF protections.
- [ ] Check roles, scopes and ownership on the backend for every protected operation.
- [ ] Do not trust frontend-only checks or role/permission values supplied in ordinary request bodies.
- [ ] Plan key rotation and user/session revocation rather than assuming JWT expiry solves every incident.

## 14. Common misunderstandings corrected

| Misunderstanding | Correct understanding |
|---|---|
| JWT is encrypted. | A normal signed JWT is Base64URL-encoded and signed, not encrypted. Its payload is readable. |
| Decoding a token proves it is valid. | Only successful signature and claim validation can establish token validity. |
| JWT and OAuth2 are the same. | JWT is a token format; OAuth2 is an authorization framework. |
| Bearer token means JWT. | Bearer describes presentation. The token may be JWT or opaque. |
| OAuth2 always returns JWT. | OAuth2 access tokens can be opaque or structured. |
| A valid token means the user can do anything. | Authentication must be followed by authorization checks. |
| Stateless JWT means the app never needs a database. | The app may still look up user state, roles, ownership or revocation. |
| `OAuth2PasswordBearer` validates the JWT. | It extracts a bearer token and defines an OpenAPI security scheme. Your dependency must validate it. |
| Hiding a button secures an endpoint. | Security checks belong on the backend. |
| Changing a JWT secret revokes one user's token. | With a shared symmetric key, changing the key can invalidate every token signed by that key, not just one user's token. |

## 15. How the supplied videos fit together

The transcripts overlap, so watching every video from beginning to end is inefficient. Use them in this order and focus on the learning objective shown:

| Order | Video/source from your material | What to learn from it |
|---:|---|---|
| 1 | **Sriniously - Authentication and authorization for backend engineers** ([video]((https://youtu.be/A95rliroC8Q?si=WpwVKu_CdAKFDwmL)) | Broad mental model: identity, permissions, authentication methods, authorization and RBAC. |
| 2 | **Piyush Garg - Token vs Session Authentication** ([video](https://youtu.be/QzntvHz23tw?si=T0lBGfy0miDalobI))| How stateful sessions and stateless tokens differ. The transcript you supplied did not include a video URL. |
| 3 | **ByteByteGo - Session vs JWT: The Differences You May Not Know!** ([video](https://youtu.be/fyTxwIa-1U0?si=-bEcn_X9Cfr_7AFX))| Session store, JWT validation, scaling, expiry, refresh tokens and revocation trade-offs. |
| 4 | **ByteByteGo - Why is JWT popular?** ([video](https://youtu.be/P2CPd9ynFLg)) | JWT structure, claims, signing, limitations and practical security. |
| 5 | **IT k Funde - JWT vs OAuth, Explained Simply Under 5 Mins** ([video](https://youtu.be/zriMiuFkzKU?si=jve3tGtZLf5Izwl7))| Separate the token format from the authorization framework. |
| 6 | **Chai aur Code - What is JWT token and JWT vs Sessions** ([video](https://youtu.be/xrj3zzaqODw)) | A longer conceptual explanation of JWT, sessions, claims and key handling. Correct the transcript's use of “encryption”: ordinary signed JWTs are not encrypted. |
| 7 | **ByteMonk - API Authentication: JWT, OAuth2, and More** ([video](https://youtu.be/xJA8tP74KD0)) | Compare API key, basic, JWT and OAuth approaches; distinguish authentication from authorization. |
| 8 | **Yash Jain - What Is JWT & How to Use It in FastAPI | Authentication Explained** ([video](https://youtu.be/iU_-_ItirnQ)) | Follow the login endpoint, token creation, Bearer header, token verification and FastAPI `Depends` pattern. |

Do not repeat all the overlapping videos. The highest-value practical pairing is the conceptual JWT/session material followed by Yash Jain's FastAPI implementation, then the official FastAPI security tutorial.

## 16. Suggested hands-on implementation sequence

Build one small API and implement these stages yourself:

1. **User registration:** validate input; hash the password; store the user and hash.
2. **Login:** retrieve the user; verify the submitted password; return an access token.
3. **Token utility:** issue a signed token with `sub`, `iat` and `exp`; validate it with a fixed allowed algorithm.
4. **Current-user dependency:** extract Bearer token, verify it, resolve the user and reject inactive/missing users.
5. **Protected endpoint:** implement `/users/me` and confirm that no token or an invalid token results in `401`.
6. **Authorization:** add an admin-only endpoint and a resource-owner-only update/delete endpoint; confirm forbidden access results in `403`.
7. **Token lifecycle:** test expiry; document how logout, revocation and refresh would work in your chosen design.
8. **Tests:** cover valid login, wrong password, missing token, malformed token, expired token, disabled account, insufficient role and wrong resource owner.

Do not add Redis, an external identity provider, refresh-token rotation or OAuth scopes until the basic flow is clear. Add them when the requirements justify them.

## 17. References

### Official FastAPI documentation

- [OAuth2 with Password (and hashing), Bearer with JWT tokens](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)
- [OAuth2 scopes](https://fastapi.tiangolo.com/advanced/security/oauth2-scopes/)
- [Security utilities reference](https://fastapi.tiangolo.com/reference/security/)

### Standards

- [RFC 7519 - JSON Web Token (JWT)](https://www.rfc-editor.org/rfc/rfc7519)
- [RFC 6749 - The OAuth 2.0 Authorization Framework](https://www.rfc-editor.org/rfc/rfc6749)
- [RFC 6750 - OAuth 2.0 Bearer Token Usage](https://www.rfc-editor.org/rfc/rfc6750)
- [RFC 9700 - Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700)
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html)

### Security guidance

- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [OWASP Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

---

**Previous →** [Authentication and Authorization in FastAPI](./README.md) | **Back →** [FastAPI Fundamentals](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals)
