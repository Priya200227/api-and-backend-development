## What is a JWT?

JWT stands for JSON Web Token. 

A JWT is a compact token sent by clients to prove they are authenticated. Tokens are signed with a secret key, so the server can verify they haven't been tampered with. No server-side session storage is needed - everything needed to verify is inside the token.


### How does JWT work?
``` text
User logs in with credentials -> Server verifies login and generates a JWT token -> Client includes this token in the Authorization header for future requests -> Server checks token validity before responding.
```
This pattern makes scalable and stateless authentication possible.

When building login and protected routes in FastAPI, you'll typically use:

1. **OAuth2 with Password Flow and Bearer Token**
FastAPI supports this flow and integrates with JWT tokens.

2. **JWT Token Generation Libraries** like python-jose or PyJWT
These help create and validate signed tokens.

3. **Password Hashing Library** like passlib(argon2)
Passwords must be stored securely (not in plain text)
