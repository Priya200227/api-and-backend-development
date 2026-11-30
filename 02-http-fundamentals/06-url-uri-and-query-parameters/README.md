# 06. URL, URI and Query Parameters


> [!NOTE]
>
> **Section:** 
> 
> **Purpose:**


![URI components diagram](assets/uri-components.svg)
## 1. URI vs. URL

A **URI (Uniform Resource Identifier)** is a compact sequence of characters used to identify a resource.

A **URL (Uniform Resource Locator)** is a type of URI that identifies a resource and provides a way to locate it, commonly through a scheme and location.

In everyday web development, people often say “URL” when referring to an HTTP URI.

## 2. Anatomy of a URL

Consider:

```text
https://api.example.com:8443/v1/products/42?currency=INR&include=reviews#reviews
```

```mermaid
flowchart TD
    A[https://api.example.com:8443/v1/products/42?currency=INR&include=reviews#reviews]
    A --> B[Scheme: https]
    A --> C[Authority: api.example.com:8443]
    A --> D[Path: /v1/products/42]
    A --> E[Query: currency=INR and include=reviews]
    A --> F[Fragment: reviews]
```

| Component | Example | Meaning |
|---|---|---|
| Scheme | `https` | Identifies the URI scheme. |
| Authority | `api.example.com:8443` | Includes host and optional port; may also include user information in URI syntax. |
| Host | `api.example.com` | Identifies the destination host. |
| Port | `8443` | Optional port number. |
| Path | `/v1/products/42` | Identifies a path within the target. |
| Query | `currency=INR&include=reviews` | Additional URI data, often used by applications as parameters. |
| Fragment | `reviews` | Identifies a secondary resource/location within the representation. |

A fragment is generally processed by the user agent and is not sent as part of the HTTP request target to the server.

## 3. Path parameters vs. query parameters

### Path parameter

A path segment commonly identifies a particular resource:

```http
GET /products/42
```

Here, `42` is commonly interpreted by the API as a product identifier.

### Query parameters

Query parameters commonly filter, sort, search, paginate, or control representation options:

```http
GET /products?category=books&sort=price&page=2
```

The distinction is a design convention, not a universal syntax rule. The API contract defines how path and query components are interpreted.

## 4. Common query parameter use cases

| Use case | Example |
|---|---|
| Filtering | `?status=active` |
| Sorting | `?sort=price` |
| Pagination | `?page=2&limit=20` |
| Search | `?q=wireless+keyboard` |
| Field selection | `?fields=id,name,price` |
| Representation option | `?currency=INR` |

For larger or sensitive inputs, consider whether a request body is more appropriate. URLs can be recorded in browser history, proxy logs, analytics, and server logs.

## 5. Percent-encoding

Some characters have reserved meanings in URI syntax. Percent-encoding represents an octet using `%` followed by two hexadecimal digits.

For example:

```text
space       -> %20
& in a value -> %26
```

Do not manually concatenate arbitrary user input into a URL. Use a URL builder or HTTP client that correctly encodes parameter names and values.

## 6. Repeated query parameters

A URI can contain repeated parameter names:

```text
/products?tag=audio&tag=wireless
```

The API must define whether repeated parameters represent a list, the first value, the last value, or an invalid request. There is no universal interpretation across all APIs.

## 7. URL design considerations

- Use stable, meaningful resource paths.
- Avoid exposing internal database implementation details unnecessarily.
- Define case sensitivity and trailing-slash behaviour.
- Document defaults and allowed values for query parameters.
- Validate and bound pagination parameters.
- Avoid putting passwords, API keys, or sensitive personal data in URLs.
- Remember that fragments are not sent to the server in normal HTTP requests.

## 8. Common misconceptions

- **URI and URL are exactly the same term.** URL is a kind of URI.
- **The fragment is sent to the server.** The fragment is normally handled by the user agent and excluded from the HTTP request target.
- **Everything after `?` is a path parameter.** It is the query component.
- **Query parameter meaning is standardized by HTTP.** The syntax is defined generically; the application defines parameter semantics.
- **Percent-encoding is encryption.** It is encoding, not confidentiality.

## 9. Quick revision

1. What is the relationship between URI and URL?
2. Identify the scheme, authority, path, query, and fragment in the example.
3. When would you use a path parameter rather than a query parameter?
4. Why should secrets not be placed in query strings?
5. What does percent-encoding do?

## References

- [RFC 3986 — URI Generic Syntax](https://www.rfc-editor.org/rfc/rfc3986.html)
- [WHATWG URL Standard](https://url.spec.whatwg.org/)
- [MDN — URI](https://developer.mozilla.org/en-US/docs/Glossary/URI)
- [MDN — URL](https://developer.mozilla.org/en-US/docs/Web/API/URL)

## Navigation

[← Previous: HTTP Headers](../05-http-headers/README.md) · [HTTP Fundamentals](../README.md) · [Next: JSON and Serialization →](../07-json-and-serialization/README.md)

