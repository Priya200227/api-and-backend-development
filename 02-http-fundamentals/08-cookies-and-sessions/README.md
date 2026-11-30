# 08. Cookies and Sessions

> [!NOTE]
>
> **Purpose:** Understand how browsers store and return cookies, how applications use session identifiers to maintain user state across separate HTTP requests, how server-side sessions are created and invalidated, and how cookies, sessions and access tokens differ. Learn the cookie attributes and security controls that protect browser-based authentication.
>
> **Scope:** This chapter focuses on browser cookies, server-side sessions, session-based authentication, token-based authentication at a conceptual level, and the related security risks. It builds on the `Cookie` and `Set-Cookie` header introduction in [05. HTTP Headers](../05-http-headers/README.md).

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## Learning resources and how to use them

The three videos cover complementary parts of this topic.

| Resource | Best use | Topics from the transcript |
|---|---|---|
| [HTTP Headers and Cookies — Zach Gollwitzer](https://youtu.be/DxeSGUM16_4?si=hV3wKH_YIi7z_gfZ) | Start here | HTTP request/response headers, `Set-Cookie`, `Cookie`, browser storage, cookie expiry |
| [HTTP Cookies Crash Course — Hussein Nasser](https://youtu.be/sovAIX4doOE?si=UfBw6uLSvS4HhieP) | Deep dive | Cookie creation, Domain and Path, Expires and Max-Age, SameSite, HttpOnly, Secure, third-party cookies, tracking and cookie security |
| [Difference between Cookies, Session and Tokens — Valentin Despa](https://www.youtube.com/@vdespa) | Finish here | Login flow, server-side session ID, server-side state, token-based access, JWT, and the differences between sessions and tokens |

### Suggested viewing order

1. Watch Zach Gollwitzer first to understand the two HTTP headers and their round trip.
2. Watch Hussein Nasser for cookie creation, scope, lifetime, attributes and security.
3. Watch Valentin Despa to connect cookies to server-side sessions and compare session-based authentication with access tokens.

Useful transcript locations:

- **Zach Gollwitzer:** HTTP headers around 0:25–7:15; `Set-Cookie` and `Cookie` around 7:15–14:41; cookie expiry around 14:46–17:15.
- **Hussein Nasser:** cookie creation around 4:14–14:31; cookie properties around 14:46–44:07; cookie types around 44:07–1:02:00; security around 1:02:01–1:09:17.
- **Valentin Despa:** login and server-side session around 0:01–5:58; token-based access around 6:06–9:22; session-cookie vs token comparison around 9:23–11:25.

Hussein's demonstrations use browser JavaScript and a Node/Express server. Use the video to understand browser behaviour, not as a requirement to learn JavaScript or Express for this repository. The practical HTTP client example in this chapter uses Python.

**Terminology correction to remember while watching:** a browser does not send a cookie to every request on the internet. It sends a stored cookie only when its host/domain, path, secure-transport, SameSite and other browser rules allow it. Browser privacy features can impose additional restrictions.

## 1. Why do cookies exist?

HTTP is a **stateless application protocol**. The meaning of one request does not automatically depend on a previous request. A server does not inherently remember that a particular browser signed in, added a product to a cart, or selected a language.

Web applications often need continuity across requests:

- Keep a user signed in while navigating between pages.
- Maintain a shopping cart.
- Remember a language or display preference.
- Associate requests with a server-side workflow.
- Support application-specific personalization.

A **cookie** is a small piece of data stored by a user agent, commonly a browser. A server can ask the browser to store a cookie and the browser can return it in later matching requests.

Cookies are one mechanism for carrying state across HTTP requests. They do not change HTTP into a stateful protocol.

![Cookie header exchange](../assets/08-cookies-and-sessions/01-cookie-header-round-trip.png)

## 2. The `Set-Cookie` and `Cookie` headers

The cookie exchange uses two different HTTP header fields.

### `Set-Cookie`: server → browser

A server sends a `Set-Cookie` response header to ask the browser to store or update a cookie.

```http
HTTP/1.1 200 OK
Set-Cookie: session_id=abc123; Path=/; Secure; HttpOnly; SameSite=Lax
```

The browser processes the cookie and its attributes. The cookie may then be stored if it passes the browser's rules.

### `Cookie`: browser → server

For a later request where the cookie is applicable, the browser can send the stored name-value pair in the `Cookie` request header:

```http
GET /account HTTP/1.1
Host: app.example.com
Cookie: session_id=abc123
```

The `Cookie` request header normally carries cookie name-value pairs. Attributes such as `Secure`, `HttpOnly`, `SameSite`, `Path` and `Expires` are not repeated in the request header; they are rules the browser uses when deciding whether to send the cookie.

| Header | Direction | Responsibility |
|---|---|---|
| `Set-Cookie` | Response: server → browser | Asks the browser to store/update a cookie and its attributes. |
| `Cookie` | Request: browser → server | Returns applicable stored cookie name-value pairs. |

A response can contain multiple separate `Set-Cookie` header fields. Do not combine them into one comma-separated field.

### Important: cookies are not sent everywhere

A browser evaluates whether a cookie matches the request. Relevant checks include:

- Host-only or `Domain` matching.
- `Path` matching.
- `Secure` and the request scheme.
- `SameSite` and the request context.
- Expiry and browser privacy/storage policy.

Third-party cookie restrictions and partitioning behaviour can also vary across browsers. Do not assume identical behaviour in every browser or embedded webview.

## 3. Cookie scope and lifetime

A cookie contains a name-value pair plus optional attributes. The attributes influence where it is sent and how long the browser retains it.

![Cookie scope and lifetime](../assets/08-cookies-and-sessions/03-cookie-scope-and-lifetime.png)

### Domain

If the `Domain` attribute is omitted, the cookie is generally host-only: it is returned to the host that set it.

```http
Set-Cookie: session_id=abc123; Path=/; Secure; HttpOnly
```

A server may set a valid `Domain` attribute to make a cookie available to the specified domain and matching subdomains:

```http
Set-Cookie: preference=dark; Domain=example.com; Path=/
```

Do not use a broad `Domain` attribute unless subdomain sharing is genuinely needed. A cookie is not scoped by port in the way an origin is; do not treat different ports on the same host as a cookie-isolation boundary.

### Path

`Path` limits the request paths for which a browser sends a cookie.

```http
Set-Cookie: checkout_state=xyz; Path=/checkout
```

This is useful for scoping, but **Path is not a strong security boundary**. Do not rely on it to isolate mutually untrusted applications.

### Expires and Max-Age

These attributes control the browser cookie's lifetime.

```http
Set-Cookie: remember_device=abc; Max-Age=604800; Path=/; Secure
```

- `Expires` gives an expiration date/time.
- `Max-Age` gives a lifetime in seconds.
- If both are present, `Max-Age` takes precedence.

A cookie without `Expires` or `Max-Age` is commonly called a **session cookie**. It is normally removed when the browser session ends, but browser session-restore behaviour can affect this. A persistent cookie has an explicit lifetime.

**Do not confuse a session cookie with a server-side login session.** The former describes the browser cookie's lifetime; the latter describes application state maintained by the server.

## 4. Security-related cookie attributes

These attributes reduce specific risks. They are not interchangeable and none of them alone makes an application secure.

![Cookie security attributes](../assets/08-cookies-and-sessions/04-cookie-security-attributes.png)

| Attribute | What it does | What it does not do |
|---|---|---|
| `Secure` | Restricts cookie transmission to secure schemes such as HTTPS. | Does not encrypt the cookie by itself or replace TLS. |
| `HttpOnly` | Prevents page JavaScript from reading the cookie through APIs such as `document.cookie`. | Does not stop the browser sending the cookie with an eligible request. |
| `SameSite=Strict` | Withholds the cookie in cross-site request contexts. | Can disrupt legitimate navigation from external sites. |
| `SameSite=Lax` | Allows some cross-site top-level navigations using safe methods, while restricting many other cross-site contexts. | Is not a complete CSRF defense. |
| `SameSite=None` | Allows cross-site cookie sending when browser policy permits it. | Requires `Secure`; does not override browser third-party-cookie restrictions. |

**Same-site is not the same as same-origin.** Two subdomains can be different origins but still be considered same-site for cookie policy. Do not use `SameSite` as a substitute for origin checks or authorization.

### Recommended attributes for a browser session cookie

A common secure starting point is:

```http
Set-Cookie: __Host-session=<opaque-random-id>; Path=/; Secure; HttpOnly; SameSite=Lax
```

The `__Host-` prefix is enforced by supporting browsers with additional requirements: the cookie must be set from a secure origin, include `Secure`, use `Path=/`, and omit `Domain`. This helps prevent subdomains from setting or overriding a host-wide cookie with that name.

Choose `Strict` or `Lax` according to the application's navigation and authentication requirements. Set `SameSite` explicitly rather than relying on browser defaults. If cross-site cookie use is necessary, `SameSite=None; Secure` is required, and other CSRF protections remain important.

## 5. What is a server-side session?

A **session** is application state associated with a series of interactions from a user or client. In a common server-side session design:

- The server creates a session after successful authentication.
- The server generates a hard-to-guess session identifier.
- The browser stores that identifier in a cookie.
- The server stores the session data in a database, Redis, an in-memory store, or another session repository.
- The browser sends the identifier with later eligible requests.
- The server uses the identifier to find and validate the corresponding session.

Example of a simplified server-side session record:

```text
Session store

session_id (lookup key)
    └── user_id: 42
        roles: ["customer"]
        created_at: ...
        last_activity: ...
        expires_at: ...
```

The browser holds the opaque identifier, not the full trusted session record.

![Server-side session architecture](../assets/08-cookies-and-sessions/02-server-side-session-architecture.png)

### Why use an opaque session identifier?

The server should not trust arbitrary user-supplied cookie values as proof of identity or permission. A session ID should be generated using a cryptographically secure random generator, be sufficiently unpredictable, and be validated against server-side session state.

The server must still check whether the session is valid and whether the authenticated user is authorized to perform the requested operation.

### Where can the session be stored?

The session repository does not have to be a single database table. Common options include:

- In-memory session storage for a single-process or development setup.
- Redis or another shared in-memory store.
- A relational or document database.
- A dedicated distributed session service.

The storage choice affects scalability, failover, persistence and operational complexity.

## 6. Session lifecycle: login to logout

A typical cookie-based session lifecycle looks like this:

1. The user submits login credentials over HTTPS.
2. The server validates the credentials and any required additional authentication.
3. The server creates a new session and rotates the session ID after authentication.
4. The server stores session state and returns the new session ID using `Set-Cookie`.
5. The browser stores the cookie and sends it on later matching requests.
6. The server validates the session, checks expiry/revocation, and enforces authorization.
7. When the user logs out or the session expires, the server invalidates the server-side session and instructs the browser to clear the cookie.

### Cookie expiry vs. server session expiry

These are separate controls:

- **Cookie expiry:** tells the browser how long to retain/send the cookie.
- **Session expiry:** tells the application how long the server-side session remains valid.

A cookie can remain in the browser after its corresponding server-side session has expired. In that case, the identifier is no longer useful. Conversely, clearing the browser cookie does not automatically invalidate the server-side session.

### Logout must invalidate server state

A robust logout operation should:

1. Invalidate or revoke the server-side session.
2. Expire the browser cookie using the same cookie name and matching scope.
3. Ensure that reuse of the old session ID is rejected.

Closing a browser window is not a reliable way to log out. Enforce server-side idle and absolute timeouts, and provide an explicit logout action.

### Timeouts and session renewal

Enforce session lifetime on the server:

- **Idle timeout:** invalidate the session after a defined period without activity.
- **Absolute timeout:** invalidate the session after a maximum lifetime, even if the user remains active.
- **Renewal / rotation:** periodically issue a new session ID and invalidate the old one according to the application's design.

The browser's cookie expiry is not a replacement for these server-side controls.

### Session ID rotation

Regenerate the session ID after authentication and after privilege changes. This helps defend against **session fixation**, where an attacker attempts to make a victim use a session identifier already known to the attacker.

### Clearing a cookie during logout

A server can instruct the browser to expire a cookie by sending a matching cookie name and scope with an expired lifetime, for example:

```http
Set-Cookie: __Host-session=; Path=/; Max-Age=0; Secure; HttpOnly; SameSite=Lax
```

The application must also invalidate the server-side session. Clearing the browser cookie alone is not enough.

## 7. Cookies vs. sessions vs. tokens

These concepts are related, but they describe different things.

![Cookie session token comparison](../assets/08-cookies-and-sessions/05-cookie-session-token-comparison.png)

| Concept | What it is | Typical role |
|---|---|---|
| Cookie | Browser storage and HTTP transport mechanism | Stores small values and returns them on matching requests. |
| Server-side session | Application state held by the server | Remembers authenticated user/session context between requests. |
| Access token | Credential presented to a protected resource | Gives a client access according to the token's validity and granted authority. |
| JWT | A token format for representing claims | Can carry claims in a signed or encrypted structure. |

### Cookie-based session authentication

The browser commonly sends an opaque session ID:

```http
GET /account HTTP/1.1
Host: app.example.com
Cookie: __Host-session=<opaque-session-id>
```

The server looks up the session and applies its authentication and authorization rules.

### Bearer-token authentication

A client can present an access token using the `Authorization` header:

```http
GET /transactions HTTP/1.1
Host: api.example.com
Authorization: Bearer <access-token>
```

A resource server validates the token, for example through a trusted signature/key, an introspection or lookup mechanism, and applicable audience, scope and expiry checks.

### Important distinctions

- A token is not automatically a JWT. Tokens can be opaque or structured.
- A JWT is not automatically encrypted. A signed JWT is generally readable by whoever has it; signing protects integrity/authenticity when correctly verified.
- A token does not automatically mean the system is stateless. Some token designs still require server-side lookup, revocation or introspection.
- A token can be stored in a cookie. Cookies describe a storage/transport mechanism; tokens describe a credential or claims artifact.
- If a bearer token is stored in a cookie, use secure transport and appropriate cookie attributes, and address CSRF because browsers may attach that cookie automatically.
- For API clients, bearer access tokens are commonly sent in the `Authorization` header. Do not put access tokens in URL query strings.
- OAuth 2.0 is an authorization framework. OpenID Connect adds an authentication layer on top of OAuth 2.0. JWT is a token format, not an authentication protocol by itself.

Use the [REST API Authentication and Authorization](../../03-rest-api-fundamentals/09-api-authentication-and-authorization/README.md) chapter for the deeper API authentication and authorization treatment.

## 8. Cookie and session security threats

![Session and cookie threats](../assets/08-cookies-and-sessions/06-session-threats-and-defences.png)

### Session hijacking

An attacker obtains a valid session identifier and reuses it to impersonate the user.

Defences include HTTPS throughout the authenticated experience, `Secure` and `HttpOnly` cookie attributes, strong session ID generation, short and appropriate session lifetimes, session rotation, XSS prevention and monitoring for suspicious session reuse.

### Session fixation

An attacker causes a victim to authenticate using a session ID the attacker already knows.

Regenerate the session ID after login and privilege changes. Do not accept arbitrary client-provided session IDs as valid new sessions.

### Cross-Site Request Forgery (CSRF)

A browser may automatically attach a valid cookie to a request initiated from another site. If the target application treats the cookie as sufficient proof of user intent, an attacker may cause the browser to submit an unwanted state-changing request.

Defences include:

- Server-validated CSRF tokens for protected state-changing requests.
- Appropriate `SameSite` cookie settings as defense in depth.
- Validating `Origin` (and, when appropriate, `Referer`) on state-changing requests.
- Keeping `GET`, `HEAD` and other safe methods free from state changes.
- Requiring re-authentication or user confirmation for sensitive operations.

**CORS is not a general CSRF defense.** CORS primarily controls whether browser JavaScript can read cross-origin responses; it does not universally stop a browser from sending a request.

### Cross-Site Scripting (XSS)

An attacker injects script that executes in the application's trusted browser context.

`HttpOnly` helps prevent JavaScript from reading the cookie directly, but it does not stop malicious script from making requests that the browser sends with the cookie. Prevent XSS through context-appropriate output encoding, safe DOM APIs, careful input handling, and an appropriate Content Security Policy.

### Third-party cookies and tracking

A third-party context can involve a resource embedded from a different site, such as an advertising or analytics service. Hussein Nasser's video demonstrates how embedded resources can create requests to other hosts and discusses tracking identifiers.

Modern browser privacy controls can block, limit or partition third-party cookies. Behaviour varies by browser and configuration. Treat tracking as a privacy and consent topic, not as an essential part of session authentication.

### Zombie cookies

The video also discusses so-called *zombie cookies*: identifiers recreated from other storage or tracking mechanisms after a user deletes ordinary cookies. This is not a normal cookie feature or a recommended application design. It is a privacy-invasive tracking pattern, so it is intentionally not included as an implementation technique.

## 9. Inspect cookies and sessions in practice

### Browser Developer Tools

In Chrome or another browser:

1. Open Developer Tools.
2. Select the **Network** tab.
3. Perform a login or another action that returns a cookie.
4. Inspect the response headers for `Set-Cookie`.
5. Inspect a later matching request for the `Cookie` request header.
6. Open the **Application / Storage** panel and inspect cookie attributes and expiry.
7. Log out and observe the cookie-clearing response and the server's session invalidation behaviour.

Do not copy real session IDs, access tokens or private cookie values into notes, screenshots, public repositories or issue trackers.

### Python practice with `requests.Session`

Python Requests provides a cookie jar that can retain cookies received from a server and send them on later matching requests. This is useful for learning HTTP client behaviour without Java or Spring Boot.

```python
import requests

base_url = "https://app.example.com"

with requests.Session() as client:
    # Submit credentials to the application's login endpoint.
    login_response = client.post(
        f"{base_url}/login",
        json={
            "username": "your-test-user",
            "password": "your-test-password",
        },
        timeout=10,
    )
    login_response.raise_for_status()

    # Inspect metadata only. Do not print cookie values.
    for cookie in client.cookies:
        print(
            cookie.name,
            cookie.domain,
            cookie.path,
            cookie.secure,
            cookie.expires,
        )

    # Requests reuses eligible cookies held in this Session.
    account_response = client.get(
        f"{base_url}/account",
        timeout=10,
    )
    account_response.raise_for_status()

    print("Account status:", account_response.status_code)
```

Use a test account and a service you control. Do not commit credentials or print session values.

**Important limitation:** Python Requests is not a web browser. Its cookie jar is useful for HTTP cookie persistence and matching, but it does not reproduce browser JavaScript access rules, SameSite enforcement, third-party-cookie policy, browser privacy partitioning or the browser's full security model.

### Python practice with a bearer token

This is a separate request style:

```python
import os
import requests

access_token = os.environ["API_ACCESS_TOKEN"]

response = requests.get(
    "https://api.example.com/transactions",
    headers={
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json",
    },
    timeout=10,
)

response.raise_for_status()
print(response.json())
```

Keep the token in a secure secret store or environment variable. Never place it in a URL or commit it to GitHub.

## 10. Common misconceptions

- **“HTTP is stateful because cookies exist.”** HTTP remains stateless; cookies are an application mechanism for carrying state between requests.
- **“A cookie and a session are the same thing.”** A cookie is stored by the browser; a server-side session is application state held by the server.
- **“A session cookie is the same as a login session.”** A session cookie is a cookie without an explicit persistent expiry. A login session has its own server-side lifecycle.
- **“Cookies are sent with every request.”** They are sent only when their scope and browser policies permit the request.
- **“The cookie contains the trusted user profile.”** A common design stores only an opaque session ID in the cookie and keeps trusted session data on the server.
- **“Deleting the browser cookie logs the user out everywhere.”** The server-side session must be invalidated or revoked.
- **“HttpOnly stops all XSS attacks.”** It limits script access to the cookie, but malicious script may still issue authenticated requests.
- **“SameSite completely prevents CSRF.”** It is defense in depth; use suitable CSRF controls and keep safe HTTP methods free from state changes.
- **“CORS is an authentication mechanism.”** It is a browser cross-origin access control mechanism, not user authentication or authorization.
- **“Every token is a JWT, and every JWT is encrypted.”** Tokens can be opaque; signed JWTs are not necessarily encrypted.
- **“A token-based design never stores state on the server.”** Some token systems use lookup, introspection, revocation or other server-side state.

## 11. Quick revision

1. Why is HTTP called stateless?
2. What is the difference between `Set-Cookie` and `Cookie`?
3. When will a browser send a stored cookie with a request?
4. What is the difference between a session cookie and a server-side login session?
5. What does `HttpOnly` protect against, and what does it not prevent?
6. Why should session IDs be regenerated after login?
7. Why must logout invalidate server-side state?
8. How does CSRF exploit automatic cookie transmission?
9. What is the difference between a cookie, a session and an access token?
10. Why is a signed JWT not necessarily confidential?

## References

### Standards

- [RFC 6265 — HTTP State Management Mechanism](https://www.rfc-editor.org/rfc/rfc6265.html) — published cookie specification.
- [IETF HTTPbis Cookie specification work](https://httpwg.org/http-extensions/draft-ietf-httpbis-rfc6265bis.html) — Internet-Draft; work in progress, not a published RFC.
- [RFC 6750 — OAuth 2.0 Bearer Token Usage](https://www.rfc-editor.org/rfc/rfc6750.html)
- [RFC 7519 — JSON Web Token (JWT)](https://www.rfc-editor.org/rfc/rfc7519.html)

### Official browser and web documentation

- [MDN — Using HTTP Cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies)
- [MDN — Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)
- [MDN — Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cookie)

### Security guidance

- [OWASP — Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [OWASP — Cross-Site Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [OWASP — Cross-Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [OWASP — Cookie Theft Mitigation](https://cheatsheetseries.owasp.org/cheatsheets/Cookie_Theft_Mitigation_Cheat_Sheet.html)

### Related chapters in this repository

- [HTTP Headers](../05-http-headers/README.md) — `Cookie` and `Set-Cookie` fields.
- [HTTP Status Codes](../04-http-status-codes/README.md) — `401`, `403` and other response outcomes.
- [REST API Authentication and Authorization](../../03-rest-api-fundamentals/09-api-authentication-and-authorization/README.md) — deeper API token and permission design.

### Related Computer Networking notes

- [TLS Fundamentals](https://github.com/Priya200227/computer-networking/tree/main/06-security/01-tls)
- [TLS Certificates](https://github.com/Priya200227/computer-networking/tree/main/06-security/02-tls-certificate)
- [TLS 1.3 Handshake](https://github.com/Priya200227/computer-networking/tree/main/06-security/04-tls-1.3-handshake)
- [HTTP Request and Response Structure](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/03-http-request-response-structure)

---

← Previous [JSON in HTTP APIs](../07-json-in-http-apis/README.md) · Next → **HTTP Fundamentals complete**
