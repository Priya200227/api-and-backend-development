# URL, URI and Query Parameters

> [!NOTE]
>
> **Section:** [URL vs URI: The Most Confused Topic Finally Makes Sense](https://youtu.be/TyfdM3EmJuc?si=G8z99EzCP1Ew_7tZ) - Cloud X Berry , [What is a URL? What is a URI? Every Part Explained Simply](https://youtu.be/igCgjWZC2fM?si=dU-OLv-7hxmgZBYG) - Demystech , [URI vs URL vs URN Explained Like You're 5](https://youtu.be/rGzMLQ3aQLw?si=AkBoxpVShZ7A8IIC) - Grind Concepts , [Understanding URI and URL Structure](https://youtu.be/9gd8RnTSIwY?si=kDkDN-W4c7N11WBO) - StudyITOps

> **Purpose:** Understand the relationship between URI, URL and URN; learn how to read the components of an HTTP URL; distinguish path parameters from query parameters; and use percent-encoding safely when building API requests.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## Learning resources

The videos you collected fit together as follows:

| Resource | What it contributes | Recommended use |
|---|---|---|
| [URL vs URI: The Most Confused Topic Finally Makes Sense - Cloud X Berry](https://youtu.be/TyfdM3EmJuc?si=G8z99EzCP1Ew_7tZ) | URI vs URL vs URN, identifiers vs locators, API URL terminology, and relative references. | Start here for the core distinction. |
| [What is a URL? What is a URI? Every Part Explained Simply - Demystech](https://youtu.be/igCgjWZC2fM?si=dU-OLv-7hxmgZBYG) | Scheme, host, port, path, query, fragment, DNS lookup, percent-encoding and URL safety. | **Primary video** for URL anatomy and practical reading. |
| [URI vs URL vs URN Explained Like You're 5 - Grind Concepts](https://youtu.be/rGzMLQ3aQLw?si=AkBoxpVShZ7A8IIC) | Simple conceptual distinction between URI, URL and URN, with examples. | Use as a short conceptual reinforcement. |
| [Understanding URI and URL Structure - StudyITOps](https://youtu.be/9gd8RnTSIwY?si=kDkDN-W4c7N11WBO) | Concise overview of scheme, host, port, path, query and fragment. | Quick revision. |

The videos are educational explanations, not normative specifications. Where a simplified analogy differs from the standards, the notes below follow the standards.

## 1. URI vs. URL vs. URN

### URI - Uniform Resource Identifier

A **URI** is a compact sequence of characters that identifies an abstract or physical resource.

A resource could be a web page, API resource, image, document, book, or another item described by a particular application or scheme. URI is the broad identifier concept.

### URL - Uniform Resource Locator

A **URL** is a type of URI that identifies a resource and provides a way to locate or access it.

For example:

```text
https://api.example.com/products/42
```

This tells a client to use the HTTPS scheme, contact the host `api.example.com`, and request the `/products/42` path.

A URL does not always have to contain a web host. For example, `mailto:help@example.com` uses the `mailto` scheme and identifies an email recipient.

### URN - Uniform Resource Name

A **URN** is a URI assigned under the `urn` scheme and a registered URN namespace, with the intention of providing a persistent, location-independent identifier.

For example:

```text
urn:example:book-123
```

The `example` namespace is used illustratively here.

A bare ISBN such as `9780131103627` is an identifier string, but it is not automatically a URN. It must be represented through a registered URN namespace to be a URN, for example using the ISBN namespace where applicable.

![URI URL and URN relationship](../assets/06-url-uri-query-parameters/01-uri-url-urn-relationship.png)

### Remember the relationship

- Every URL is a URI.
- A URN is also a URI.
- Not every URI is a URL.
- A URN is designed to identify independently of a current network location.

In everyday web development, developers often say “URL” for an HTTP(S) address. That is normal. Understand the distinction without getting stuck on terminology.

## 2. Anatomy of a URL

Consider this example:

```text
https://api.example.com:8443/v1/products/42?currency=INR&include=reviews#reviews
```

![URL anatomy](../assets/06-url-uri-query-parameters/02-url-anatomy.png)

| Component | Example | Meaning |
|---|---|---|
| Scheme | `https` | Identifies the URI scheme and its interpretation rules. |
| Authority | `api.example.com:8443` | The authority component; for this URL it contains host and port. |
| Host | `api.example.com` | Identifies the destination host. |
| Port | `8443` | Optional port component. |
| Path | `/v1/products/42` | Hierarchical path identifying the target within the URI scheme. |
| Query | `currency=INR&include=reviews` | Additional non-hierarchical data; applications commonly interpret it as parameters. |
| Fragment | `reviews` | Identifies a secondary resource or view within the retrieved representation. |

### Scheme

The scheme is the part before the colon:

```text
https://
```

Examples include `http`, `https`, `mailto`, and `file`. For HTTP APIs, the most common schemes are `http` and `https`.

The scheme identifies the URI scheme whose rules determine how the identifier is interpreted and used. It does not always mean a network protocol in the same way for every scheme.

### Authority, host and port

For a hierarchical URL containing an authority, the authority can contain:

```text
[userinfo@]host[:port]
```

In our example:

```text
api.example.com:8443
```

- Host: `api.example.com`
- Port: `8443`

User information is omitted from the example. Avoid putting usernames or passwords inside URLs; URLs may be copied, logged or exposed in places where credentials should not appear.

For common HTTP(S) URLs, the default ports are usually HTTP `80` and HTTPS `443`. The port can be omitted when the default applies.

### Hostname and DNS

A hostname is a human-readable name. DNS can resolve a hostname to IP address information so a client can establish network communication.

For a deeper connection to your Computer Networking work, revisit [HTTP Request and Response Structure](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/03-http-request-response-structure), which connects the URL and target with the network request journey.

### Path

The path follows the authority, when an authority is present:

```text
/v1/products/42
```

A path often represents a resource hierarchy in an API. Do not assume that a path corresponds to a real directory or file on the server. Many applications use routing rules to map paths to handlers or resources.

### Query

The query begins with `?`:

```text
?currency=INR&include=reviews
```

In many web APIs, the query is represented as key-value pairs separated by `&`. The API defines what each parameter means.

### Fragment

The fragment begins with `#`:

```text
#reviews
```

A fragment can identify a section, location or view within the representation. In normal HTTP retrieval, the fragment is handled by the client and is not sent as part of the HTTP request target.

## 3. What is sent to the server?

A browser can display the complete URL:

```text
https://api.example.com/v1/products/42?currency=INR#reviews
```

But a typical HTTP/1.1 request to the origin server uses the path and query as its request target:

```http
GET /v1/products/42?currency=INR HTTP/1.1
Host: api.example.com
```

The fragment `#reviews` is not included.

![URL fragment versus HTTP request](../assets/06-url-uri-query-parameters/03-url-fragment-vs-http-request.png)

The browser uses the scheme and authority to determine how and where to connect. The path and query identify the target and carry application-specific input. The fragment is processed on the client side.

This is important when inspecting requests in browser Developer Tools or Postman: do not expect the fragment to appear in the request sent to the server.

## 4. Absolute URLs and relative references

A complete HTTP URL is an absolute identifier:

```text
https://api.example.com/products/42
```

A relative reference can identify a resource in relation to a base URL:

```text
/products/42
../images/logo.svg
?category=books
#reviews
```

A client or application can resolve a relative reference against a base URL to obtain an absolute URL.

A relative reference is not itself a complete absolute URI. This distinction is useful when reading links in HTML, API responses and OpenAPI documents.

## 5. Path parameters vs. query parameters

Path and query components are both parts of a URI, but API designers commonly use them for different purposes.

![Path parameters versus query parameters](../assets/06-url-uri-query-parameters/04-path-vs-query-parameters.png)

### Path parameters

A path segment commonly identifies a particular resource:

```http
GET /products/42
```

Here, `42` is interpreted by the API as the product identifier.

Typical use cases include identifying a specific resource, representing nested resource relationships, and navigating a resource hierarchy.

Example:

```text
/customers/42/orders/9001
```

This may identify order `9001` belonging to customer `42`, depending on the API contract.

### Query parameters

Query parameters commonly modify or refine a request:

```http
GET /products?category=books&sort=price&page=2
```

| Use case | Example |
|---|---|
| Filtering | `?status=active` |
| Sorting | `?sort=price` |
| Pagination | `?page=2&limit=20` |
| Searching | `?q=wireless+keyboard` |
| Field selection | `?fields=id,name,price` |
| Representation option | `?currency=INR` |

The distinction is a design convention, not a universal rule enforced by HTTP. The API contract defines how each path segment and query parameter is interpreted.

## 6. Query parameter behaviour

### Key-value conventions

A common query format uses:

```text
?key1=value1&key2=value2
```

For example:

```text
/products?category=books&page=2&sort=price
```

The generic URI syntax defines the query component, but the application defines the parameter names, allowed values, defaults, and meaning.

### Repeated parameter names

A URI may contain repeated parameter names:

```text
/products?tag=wireless&tag=audio
```

An API may interpret this as a list, but this is not guaranteed by generic URI syntax. The API must define whether repeated values mean a list, first value, last value, or invalid input.

### Defaults and validation

API documentation should define default values, permitted values and data types, pagination limits, case-sensitivity, repeated-value behaviour, and handling of invalid or conflicting parameters.

## 7. Percent-encoding

URI syntax allows a defined set of characters directly. Other data octets can be represented using **percent-encoding**:

```text
%HH
```

Here, `HH` represents two hexadecimal digits for an octet.

| Original data | Percent-encoded form |
|---|---|
| Space | `%20` |
| `&` inside a value | `%26` |
| `%` | `%25` |

Example:

```text
Search value: red & blue
Encoded query value: q=red%20%26%20blue
```

![Query parameters and percent encoding](../assets/06-url-uri-query-parameters/05-query-parameters-and-percent-encoding.png)

### Important: `+` vs. `%20`

In generic URI percent-encoding, a space can be represented as `%20`.

In the common `application/x-www-form-urlencoded` query encoding used by HTML forms and many web tools, a space is represented as `+`.

Therefore, you may see both:

```text
q=red%20shoes
q=red+shoes
```

Do not blindly replace `+` with a space in every URI context. Interpret it according to the encoding rules being used.

### Percent-encoding is not encryption

Percent-encoding changes how data is represented. It does not hide or protect the data. Never put passwords, API keys, access tokens or other sensitive information in URLs. URLs can appear in browser history, server logs, proxy logs, analytics and referrer information.

## 8. Working with URLs in Python

Since you are learning APIs with Python, use the standard library module `urllib.parse` to parse and build URLs.

### Split a URL into components

```python
from urllib.parse import urlsplit

url = (
    "https://api.example.com:8443/v1/products/42"
    "?currency=INR&include=reviews#reviews"
)

parts = urlsplit(url)

print("Scheme:", parts.scheme)
print("Authority / netloc:", parts.netloc)
print("Host:", parts.hostname)
print("Port:", parts.port)
print("Path:", parts.path)
print("Query:", parts.query)
print("Fragment:", parts.fragment)
```

Python's `urlsplit()` exposes the authority using the historical property name `netloc`. In modern URI terminology, `authority` is the preferred term.

### Parse query parameters

```python
from urllib.parse import parse_qs, urlsplit

url = "https://api.example.com/products?tag=wireless&tag=audio&page=2"

parts = urlsplit(url)
params = parse_qs(parts.query)

print(params)
```

The repeated `tag` values are represented as a list.

### Build a query string safely

```python
from urllib.parse import urlencode

params = {
    "q": "red shoes",
    "tag": ["wireless", "audio"],
    "page": 2,
}

query_string = urlencode(params, doseq=True)

print(query_string)
```

`doseq=True` expands list values into repeated parameters. Python's default form-style encoding uses `+` for spaces.

Use URL parsing and encoding functions instead of manually concatenating untrusted input into URL strings.

## 9. URL design and security considerations

- Use meaningful and stable resource paths.
- Keep resource identifiers and collection filters conceptually clear.
- Document parameter defaults, types and allowed values.
- Validate query parameters on the server.
- Apply sensible limits to pagination and filtering inputs.
- Encode parameter values using a proper URL builder.
- Do not place credentials or sensitive personal information in URLs.
- Do not treat percent-encoding as encryption.
- Be careful with lookalike domains and misleading subdomains when inspecting links.
- Remember that a URL fragment is not sent to the HTTP server.

### Reading a hostname carefully

Consider:

```text
https://secure.example.com.attacker.com/login
```

The hostname is `secure.example.com.attacker.test`. The registered domain in this example is `attacker.com`, not `example.com`.

When checking a suspicious link, inspect the actual hostname from right to left. Do not trust a familiar-looking word merely because it appears at the beginning of the host.

## 10. Common misconceptions

- **URI and URL are identical terms.** URL is a type of URI.
- **Every URL contains a host.** Some schemes, such as `mailto`, do not use a web host.
- **A bare ISBN is automatically a URN.** A URN requires the `urn` scheme and a registered namespace.
- **The path is always a real folder on the server.** Application routing often interprets paths.
- **The fragment is sent to the HTTP server.** It is normally handled by the client and excluded from the HTTP request target.
- **Query parameters are standardized application instructions.** Generic URI syntax defines the query component; the API defines its meaning.
- **Repeated query parameters always mean a list.** The API contract decides how they are interpreted.
- **`+` and `%20` mean the same thing in every context.** `+` represents a space in form-style encoding, not universally in all URI components.
- **Percent-encoding protects secrets.** It is encoding, not encryption.

## References

### Standards

- [RFC 3986 - URI: Generic Syntax](https://www.rfc-editor.org/rfc/rfc3986.html)
- [RFC 8141 - Uniform Resource Names (URNs)](https://www.rfc-editor.org/rfc/rfc8141.html)
- [WHATWG URL Standard](https://url.spec.whatwg.org/)

### Official Python documentation

- [Python - `urllib.parse`](https://docs.python.org/3/library/urllib.parse.html)

### Technical references

- [MDN - URI Reference and Components](https://developer.mozilla.org/en-US/docs/Web/URI/Reference)
- [MDN - URI Query](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Query)
- [MDN - URI Fragment](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Fragment)

### Related Computer Networking notes

- [HTTP Request and Response Structure](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/03-http-request-response-structure)

---

← Previous [HTTP Headers](../05-http-headers/README.md) · Next → [JSON and Serialization](../07-json-and-serialization/README.md)
