# API Security, Authentication and Authorization

> [!NOTE]
>
> **Section:** REST API Design Like a Senior Engineer - [System Design Lab](https://youtu.be/BvtIqaiabJA?si=fWE1yQrZGV4gH2iT) (1:40:22–2:04:59: authentication, authorization and API security).
>
> **Purpose:** Understand how an API identifies callers, decides what they are allowed to access, and protects resources from common authentication and authorization mistakes.

[← Back to REST API Fundamentals](../README.md)

## Overview

An API may expose private data and operations such as reading an order, changing a profile or issuing a payment. Security must answer two separate questions: **who is making the request, and what is that caller allowed to do?**

This chapter introduces the concepts and common API risks. It does not teach a complete login system or a framework-specific security implementation; those will be practised later with FastAPI.

## 1. Authentication vs. authorization

- **Authentication** verifies the identity of a caller. *Who are you?*
- **Authorization** decides whether that authenticated caller may perform a particular action on a particular resource. *What are you allowed to do?*

For example, a caller may have a valid access token, but that does not automatically permit access to every order or profile.

| Situation | Typical HTTP response |
|---|---|
| Credentials are missing, invalid or expired | `401 Unauthorized` |
| The caller is authenticated but lacks permission | `403 Forbidden` |

An API may deliberately return `404 Not Found` instead of revealing that a protected resource exists. The exact response policy should be consistent and documented. For the full status-code meanings, see [HTTP Fundamentals - HTTP Status Codes](../../02-http-fundamentals/04-http-status-codes/README.md).

![Authentication verifies the caller; authorization checks the requested action and resource](../assets/07-api-security-authentication-and-authorization/01-authentication-vs-authorization.png)

## 2. Common ways callers prove identity or present access

Different API consumers can use different credential mechanisms. Choose one according to the caller and the security requirements; do not assume one method fits every API.

| Mechanism | What it is useful for | Important point |
|---|---|---|
| **API key** | Identifying an application, project or integration | Usually identifies the calling application, not an individual user. Restrict, protect and rotate keys; do not put them in URLs. |
| **Basic authentication** | Sending a username and password with a request | The credentials are Base64-encoded, not encrypted. Use only over HTTPS; prefer stronger approaches for modern user authentication. |
| **Session cookie** | Browser-based login backed by server-side session state | Browsers attach matching cookies automatically. Cookie attributes, session expiry and CSRF protection are covered in [HTTP Fundamentals - Cookies and Sessions](../../02-http-fundamentals/08-cookies-and-sessions/README.md). |
| **Bearer access token** | Presenting a credential that grants access to protected operations | Anyone holding the token may be able to use it. Protect it, limit its lifetime and permissions, and send it in the `Authorization` header over HTTPS. |

A few terms are easy to confuse:

- **OAuth 2.0** is an authorization framework commonly used for delegated access. It lets an application obtain limited access without handling the user's password itself.
- **OpenID Connect (OIDC)** adds an identity layer on top of OAuth 2.0 for authentication and user identity.
- **JWT (JSON Web Token)** is a format for representing claims. It is not an authentication protocol, and an access token does not have to be a JWT. A signed JWT is normally readable: signing protects integrity, not confidentiality. Never put secrets in a merely signed token.

For the `Authorization` header itself, refer to [HTTP Fundamentals - HTTP Headers](../../02-http-fundamentals/05-http-headers/README.md). Detailed OAuth flows and token implementation belong in the later FastAPI/security practice, not this introductory chapter.

## 3. How authorization decisions are made

Authorization can be based on roles, attributes or explicit access lists:

| Model | Permission is based on | Example |
|---|---|---|
| **RBAC** - Role-Based Access Control | The caller's assigned role | A moderator can remove reported comments. |
| **ABAC** - Attribute-Based Access Control | Attributes of the caller, resource or context | Only followers can view a private post. |
| **ACL** - Access Control List | A list of callers allowed to access a resource | Only selected users can view a private story. |

Whichever model is used, permission checks must happen on the server. Hiding a button in the frontend is not an access-control mechanism.

## 4. Common API security failures

The following examples are especially relevant when designing resource-oriented APIs:

| Risk | Example | Basic defence |
|---|---|---|
| **BOLA** - Broken Object Level Authorization | A caller changes `/orders/42` to `/orders/43` and can read another customer's order. | Check that the caller may access the specific object on every relevant request. |
| **Broken object-property authorization / mass assignment** | A profile update accepts `"role": "admin"`, or a response exposes a private field. | Allow only approved writable fields and return only fields the caller may read. |
| **Broken Function Level Authorization** | A normal user calls an admin-only endpoint. | Check permissions for the requested operation, not just whether the caller is logged in. |
| **Unrestricted resource consumption** | Automated callers repeatedly trigger expensive operations or oversized requests. | Apply rate limits and sensible limits to page sizes, uploads and expensive operations. |

These risks are included in the [OWASP API Security Top 10 (2023)](https://api-security.owasp.org/editions/2023/en/0x11-t10/). The list is a useful awareness guide, not a complete security-testing checklist.

![Authorization checks protect operations, individual resources and individual fields](../assets/07-api-security-authentication-and-authorization/02-api-authorization-checkpoints.png)

## 5. Practical security checklist

When designing or reviewing an API:

- Use **HTTPS** for requests that carry credentials or sensitive data.
- Authenticate protected operations and authorize the requested **function, object and fields** on the server.
- Apply least privilege: give callers only the access they need.
- Store passwords using a dedicated, salted password-hashing algorithm such as **Argon2id** or **bcrypt**; never store plaintext passwords or use fast general-purpose hashes for password storage.
- Treat API keys, cookies and access tokens as credentials. Keep them out of URLs, source code and logs; restrict and rotate them as appropriate.
- Validate inputs and use parameterized database queries. See [Validation and Error Handling](../05-validation-and-error-handling/README.md) for the API-boundary validation concepts.
- Rate-limit login attempts and sensitive or expensive operations.
- Do not expose stack traces, database errors or secrets in API responses.

> [!IMPORTANT]
>
> **CORS is not authentication or authorization.** It controls which browser origins may access responses through browser scripts; it does not replace server-side permission checks. If a browser automatically sends session cookies, protect state-changing requests against CSRF as well. See [Cookies and Sessions](../../02-http-fundamentals/08-cookies-and-sessions/README.md).

## Quick revision

- **Authentication:** verifies who the caller is.
- **Authorization:** decides what the caller may do and access.
- **API key:** commonly identifies an application or project; it is not automatically a user identity.
- **OAuth 2.0:** delegated authorization; **OIDC:** identity layer; **JWT:** token format.
- **BOLA:** missing permission check for a specific object.
- **Mass assignment / broken property authorization:** caller reads or changes fields they should not control.
- **RBAC, ABAC and ACL:** role-, attribute- and list-based permission models.
- Protect credentials, use HTTPS, check permissions on the server and apply rate limits.

## References

- [OWASP API Security Top 10 (2023)](https://api-security.owasp.org/editions/2023/en/0x11-t10/) - Common API-specific risks.
- [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) - Practical REST API security guidance.
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) - Password hashing recommendations.
- [RFC 9700 - Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700.html) - Current OAuth 2.0 security guidance.
- [RFC 7519 - JSON Web Token (JWT)](https://www.rfc-editor.org/rfc/rfc7519.html) and [RFC 8725 - JWT Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725.html).
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) - Authentication and identity layer on OAuth 2.0.

---

← Previous [Collection Queries and Pagination](../06-collection-queries-and-pagination/README.md) · Next → [API Documentation and OpenAPI](../08-api-documentation-and-openapi/README.md)

