# 08. Cookies and Sessions

![Cookie and server-side session flow diagram](assets/cookies-session-flow.svg)
## 1. The problem: HTTP is stateless

HTTP requests are independent at the protocol level. A server does not automatically know that two separate requests came from the same user or browser.

Applications often need continuity for:

- Login state.
- Shopping carts.
- User preferences.
- Multi-step workflows.
- Personalization.

Cookies and sessions are common mechanisms for maintaining this application state.

## 2. What is a cookie?

A **cookie** is a small piece of state stored by a user agent (usually a browser) and sent with later matching requests according to cookie scope and policy.

A server sends a cookie using the `Set-Cookie` response header:

```http
HTTP/1.1 200 OK
Set-Cookie: session_id=abc123; Path=/; Secure; HttpOnly; SameSite=Lax
```

The browser may then send it on a later matching request:

```http
GET /account HTTP/1.1
Host: example.com
Cookie: session_id=abc123
```

The browser decides whether a cookie matches the request based on attributes and cookie rules.

## 3. Cookie lifecycle

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server
    B->>S: Initial request
    S-->>B: Set-Cookie: session_id=...
    Note over B: Store cookie according to attributes
    B->>S: Later request + Cookie header
    Note over S: Validate session identifier
    S-->>B: Response
```

A cookie is not automatically a server-side session. It is a client-side storage and transmission mechanism that can carry a session identifier or other state.

## 4. What is a session?

A **session** is an application-level way to associate multiple requests with a continuing interaction.

In a common server-side session design:

1. The server creates a session record.
2. The server generates an unpredictable session identifier.
3. The identifier is sent to the browser in a cookie.
4. The browser sends the cookie on later requests.
5. The server uses the identifier to retrieve the associated session state.

The session data may be stored in memory, a database, Redis, or another shared store.

## 5. Cookie vs. session

| Cookie | Session |
|---|---|
| Stored by the user agent | Application state, commonly stored server-side |
| Sent with matching requests | Retrieved or identified by application logic |
| Has attributes such as Path, Domain, Secure, HttpOnly, SameSite, expiry | Has application-defined lifetime, data model, and invalidation rules |
| Can store a session identifier | Can hold user/session state |
| Subject to browser policies and size limits | Storage capacity depends on the session store |

Some systems use stateless signed tokens instead of server-side sessions. Those tokens are not the same thing as a traditional server-side session, even if they are stored in a cookie.

## 6. Important cookie attributes

| Attribute | Purpose |
|---|---|
| `Expires` | Sets an absolute expiry date/time. |
| `Max-Age` | Sets a lifetime in seconds; takes precedence over Expires when both are present. |
| `Domain` | Controls which hosts may receive the cookie. |
| `Path` | Limits the request paths for which the cookie is sent; it is not a security boundary. |
| `Secure` | Restricts sending the cookie to secure channels (typically HTTPS). |
| `HttpOnly` | Prevents access through non-HTTP browser APIs such as `document.cookie`. |
| `SameSite` | Controls cross-site sending behaviour and helps mitigate CSRF in many scenarios. |

A cookie without `Expires` or `Max-Age` is generally a session cookie, but browser session restoration and privacy features can affect how long it persists in practice.

## 7. Security considerations

- Use HTTPS and the `Secure` attribute for sensitive cookies.
- Use `HttpOnly` for session identifiers that JavaScript does not need to read.
- Choose an appropriate `SameSite` policy.
- Regenerate session identifiers after authentication or privilege changes.
- Expire and invalidate sessions on logout and when compromise is suspected.
- Protect state-changing actions against CSRF; SameSite is useful but should not be treated as the only defence in every architecture.
- Never store passwords or highly sensitive secrets directly in cookies.
- Set sensible expiration and scope attributes.

Cookie security is only one part of session security. Server-side authorization and session lifecycle controls remain essential.

## 8. Cookies, sessions, and token-based authentication

These concepts are related but distinct:

- A **cookie** is a browser-managed mechanism for storing and sending data.
- A **session** is application state associated with a sequence of requests.
- A **session ID** is a reference used to look up a session.
- A **token** is a credential or claims-bearing value whose meaning depends on its format and validation rules.
- A token can be stored in a cookie, but not every cookie contains a token and not every token is a session.

## 9. Common misconceptions

- **HTTP is stateless, so login cannot persist.** Applications add state through cookies, sessions, or tokens.
- **A cookie and a session are the same thing.** A cookie is stored by the client; a session is application-level state.
- **HttpOnly prevents all attacks.** It reduces JavaScript access to the cookie but does not prevent CSRF or server-side authorization flaws.
- **Secure encrypts the cookie value.** Secure restricts transmission to secure channels; HTTPS/TLS protects data in transit.
- **SameSite replaces CSRF protection in every case.** It is one defence and must be evaluated with the application's flows and threat model.

## 10. Quick revision

1. Why do applications need cookies or sessions if HTTP is stateless?
2. What is the difference between Set-Cookie and Cookie?
3. What does HttpOnly protect against, and what does it not protect against?
4. Compare a cookie with a server-side session.
5. Why should session identifiers be regenerated after login?

## References

- [RFC 6265 — HTTP State Management Mechanism](https://www.rfc-editor.org/rfc/rfc6265.html)
- [MDN — HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies)
- [OWASP — Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [OWASP — Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

## Navigation

[← Previous: JSON and Serialization](../07-json-and-serialization/README.md) · [HTTP Fundamentals](../README.md) · [Next: REST API Fundamentals →](../../03-rest-api-fundamentals/README.md)

