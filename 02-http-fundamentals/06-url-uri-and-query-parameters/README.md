# URL, URI and Query Parameters

> [!NOTE]
>
> **Section:** [Start here for the core distinction](https://youtu.be/TyfdM3EmJuc?si=G8z99EzCP1Ew_7tZ) - Cloud X Berry · [Primary video for URL anatomy](https://youtu.be/igCgjWZC2fM?si=dU-OLv-7hxmgZBYG) - Demystech · [Short conceptual reinforcement](https://youtu.be/rGzMLQ3aQLw?si=AkBoxpVShZ7A8IIC) - Grind Concepts · [Quick revision](https://youtu.be/9gd8RnTSIwY?si=kDkDN-W4c7N11WBO) - StudyITOps
>
> **Purpose:** Understand the relationship between URI, URL and URN; learn to read the components of an HTTP URL; distinguish path parameters from query parameters; and understand how a URL connects to DNS resolution, transport ports, network routing, TLS and the HTTP request target.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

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

![URI URL and URN relationship](../assets/06-url-uri-query-parameters/01-uri-url-urn-relationship.svg)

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

![URL anatomy](../assets/06-url-uri-query-parameters/02-url-anatomy.svg)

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
https:
```

Examples include `http`, `https`, `mailto`, and `file`. For HTTP APIs, the most common schemes are `http` and `https`.

The scheme identifies the URI scheme whose rules determine how the identifier is interpreted and used. It does not always mean a network protocol in the same way for every scheme.

For an HTTPS URL, TLS protects the HTTP communication in transit. The URL's `https` scheme signals secure HTTP access; it does not by itself prove that a connection or certificate is valid.

**Computer Networking deep dive:**
- [TLS Fundamentals](https://github.com/Priya200227/computer-networking/tree/main/06-security/01-tls)
- [TLS Certificates](https://github.com/Priya200227/computer-networking/tree/main/06-security/02-tls-certificate)
- [TLS 1.3 Handshake](https://github.com/Priya200227/computer-networking/tree/main/06-security/04-tls-1.3-handshake)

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

For common HTTP(S) URLs, the default ports are usually HTTP `80` and HTTPS `443`. The port can be omitted when the default applies. Here, `8443` is explicitly specified, so the client attempts to reach that port.

**Computer Networking deep dive:**
- [Ports and Sockets](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer/08-ports-and-sockets) explains how an IP address, transport protocol and port identify a network endpoint.
- [TCP](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer/02-tcp-transport) explains the transport used by HTTP/1.1 and HTTP/2.
- [UDP](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer/01-udp-transport) is relevant to QUIC, which HTTP/3 uses.

### Hostname and DNS

A hostname is a human-readable name. DNS can resolve a hostname to IP address information so a client can establish network communication.

For this example:

```text
api.example.com
       |
       | DNS lookup
       v
IP address information
```

DNS resolution is needed when the host is a domain name and a usable answer is not already available from a cache or other source. If the URL contains an IP address literal instead of a hostname, a DNS lookup for that host is not needed.

**Computer Networking deep dive:**
- [DNS Fundamentals - How DNS Works](https://github.com/Priya200227/computer-networking/tree/main/04-dns/01-how-dns-works) explains the resolver, DNS hierarchy, authoritative answers and caching.
- [Major DNS Record Types](https://github.com/Priya200227/computer-networking/tree/main/04-dns/02-major-dns-records) explains A, AAAA, CNAME and other records used by DNS.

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

## 3. From URL to network connection

A URL is an identifier and locator; it is not a complete description of every packet's route through the network.

For a typical HTTPS request to a hostname, the high-level journey can involve:

1. **Parse the URL:** identify the scheme, host, port, path, query and fragment.
2. **Resolve the hostname:** obtain IP address information through DNS, if resolution is needed.
3. **Establish transport:** connect to the destination endpoint. HTTP/1.1 and HTTP/2 commonly use TCP; HTTP/3 uses QUIC over UDP.
4. **Establish security:** for HTTPS, establish the relevant TLS/QUIC security context and authenticate the server.
5. **Forward packets:** IP routing delivers packets toward the destination. Local-link delivery may involve a default gateway and address resolution.
6. **Send the HTTP request:** the request carries the method, request target and headers, with an optional body.
7. **Process and respond:** the server or an intermediary processes the request and returns a response.

The exact operations and ordering vary with connection reuse, caches, proxies, protocol version and deployment. For example, a browser may reuse an existing connection and skip a new DNS lookup or handshake.

**Computer Networking deep dive:**
- [Routing and Packet Travel](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing/07-routing-and-packet-travel) covers IP forwarding, next hops and packet travel.
- [ARP](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing/06-arp) covers IPv4 address-to-MAC resolution on a local link.
- [Default Gateway](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing/04-default-gateway) explains how a host reaches destinations outside its local subnet.

## 4. What is sent to the server?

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

![URL fragment versus HTTP request](../assets/06-url-uri-query-parameters/03-url-fragment-vs-http-request.svg)

The browser uses the scheme and authority to determine how and where to connect. The path and query identify the target and carry application-specific input. The fragment is processed on the client side.

This is important when inspecting requests in browser Developer Tools or Postman: do not expect the fragment to appear in the request sent to the server.

**Computer Networking deep dive:**
- [HTTP Request and Response Structure](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/03-http-request-response-structure) explains the HTTP/1.1 request line, request target, headers, blank line and optional body.
- [HTTP Overview](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/02-http-overview) connects HTTP to the application layer and compares HTTP versions.

## 5. Absolute URLs and relative references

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

## 6. Path parameters vs. query parameters

Path and query components are both parts of a URI, but API designers commonly use them for different purposes.

![Path parameters versus query parameters](../assets/06-url-uri-query-parameters/04-path-vs-query-parameters.svg)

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

## 7. Query parameter behaviour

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

## 8. Percent-encoding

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

![Query parameters and percent encoding](../assets/06-url-uri-query-parameters/05-query-parameters-and-percent-encoding.svg)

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

## 9. Working with URLs in Python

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

## 10. URL design and security considerations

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

The hostname is `secure.example.com.attacker.com`. The registered domain in this example is `attacker.com`, not `example.com`.

When checking a suspicious link, inspect the actual hostname from right to left. Do not trust a familiar-looking word merely because it appears at the beginning of the host.

**Additional Computer Networking context:** [Proxies and Reverse Proxies](https://github.com/Priya200227/computer-networking/tree/main/08-application-traffic-and-reliability/01-proxies-and-reverse-proxies) explains how an intermediary can receive a request for a public hostname and forward it to an internal backend. A URL's host is the address the client targets; it does not necessarily expose the final internal server topology.

## 11. Common misconceptions

- **URI and URL are identical terms.** URL is a type of URI.
- **Every URL contains a host.** Some schemes, such as `mailto`, do not use a web host.
- **A bare ISBN is automatically a URN.** A URN requires the `urn` scheme and a registered namespace.
- **The path is always a real folder on the server.** Application routing often interprets paths.
- **The fragment is sent to the HTTP server.** It is normally handled by the client and excluded from the HTTP request target.
- **Query parameters are standardized application instructions.** Generic URI syntax defines the query component; the API defines its meaning.
- **Repeated query parameters always mean a list.** The API contract decides how they are interpreted.
- **`+` and `%20` mean the same thing in every context.** `+` represents a space in form-style encoding, not universally in all URI components.
- **Percent-encoding protects secrets.** It is encoding, not encryption.
- **The URL describes the complete packet route.** It identifies a resource and provides access information; DNS, transport, IP routing and intermediaries determine how communication reaches the service.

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

## Related Computer Networking Notes

These notes explain the networking concepts that sit behind the URL and the HTTP request. They are cross-references, not material that needs to be copied into this chapter.

| Networking concept | Why it connects to this chapter |
|---|---|
| [DNS Fundamentals](https://github.com/Priya200227/computer-networking/tree/main/04-dns/01-how-dns-works) | Resolves a hostname into IP address information; explains recursive resolvers, authoritative DNS and caching. |
| [Major DNS Record Types](https://github.com/Priya200227/computer-networking/tree/main/04-dns/02-major-dns-records) | Explains A, AAAA and CNAME records used in name resolution. |
| [Ports and Sockets](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer/08-ports-and-sockets) | Explains how a destination port identifies the transport endpoint. |
| [TCP](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer/02-tcp-transport) | Explains reliable, ordered transport used by HTTP/1.1 and HTTP/2. |
| [UDP](https://github.com/Priya200227/computer-networking/tree/main/03-transport-layer/01-udp-transport) | Provides the underlying datagram transport for QUIC and HTTP/3. |
| [Routing and Packet Travel](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing/07-routing-and-packet-travel) | Explains how IP packets move between networks and reach remote destinations. |
| [ARP](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing/06-arp) and [Default Gateway](https://github.com/Priya200227/computer-networking/tree/main/02-ip-addressing-and-routing/04-default-gateway) | Explain local-link next-hop delivery for IPv4 traffic. |
| [TLS Fundamentals](https://github.com/Priya200227/computer-networking/tree/main/06-security/01-tls), [TLS Certificates](https://github.com/Priya200227/computer-networking/tree/main/06-security/02-tls-certificate), and [TLS 1.3 Handshake](https://github.com/Priya200227/computer-networking/tree/main/06-security/04-tls-1.3-handshake) | Explain how HTTPS authenticates the server and protects communication. |
| [HTTP Overview](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/02-http-overview) and [HTTP Request and Response Structure](https://github.com/Priya200227/computer-networking/tree/main/05-http-and-web/03-http-request-response-structure) | Explain where the request target appears in the HTTP message and how HTTP versions communicate. |
| [Proxies and Reverse Proxies](https://github.com/Priya200227/computer-networking/tree/main/08-application-traffic-and-reliability/01-proxies-and-reverse-proxies) | Explains how an intermediary can receive and forward requests between clients and backend services. |

---

← Previous [HTTP Headers](../05-http-headers/README.md) · Next → [JSON and Serialization](../07-json-and-serialization/README.md)
