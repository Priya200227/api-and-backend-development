# 07. JSON in HTTP APIs

> [!NOTE]
>
> **Purpose:** Understand how JSON is used as a data representation in HTTP APIs; how request and response bodies carry JSON; how `Content-Type` and `Accept` describe and negotiate representations; and how to send, receive, parse and validate JSON API data using Python.
>
> **Scope:** This chapter focuses on JSON *inside HTTP communication*. It does not repeat the full JSON syntax, Python serialization/deserialization functions, nested data structures, custom object conversion, or Pickle lessons already covered in the Python repository.

[← Back to HTTP Fundamentals Repository](https://github.com/Priya200227/api-and-backend-development/tree/main/02-http-fundamentals)

## Learning resources

### Primary standards and documentation

- [RFC 8259 — The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [Python — `json` module](https://docs.python.org/3/library/json.html)
- [Requests — Quickstart](https://docs.python-requests.org/en/latest/user/quickstart/)
- [FastAPI — Request Body](https://fastapi.tiangolo.com/tutorial/body/)

### Your existing Python chapter

For the deeper JSON and Python serialization lessons, use:

[Python Learning — 11. JSON & Serialization](https://github.com/Priya200227/python-learning/tree/main/11_json_%26_serialization)

That chapter already covers JSON syntax and types, `json.dump()`, `json.load()`, `json.dumps()`, `json.loads()`, nested structures, custom object conversion, Pickle, and related security concerns. Those topics are intentionally not repeated here.

## 1. Why JSON is common in HTTP APIs

**JSON (JavaScript Object Notation)** is a text-based format for representing structured data. HTTP APIs commonly use it because it is compact, language-independent, and supported by many programming languages and tools.

Keep the roles separate:

| Concept | Responsibility |
|---|---|
| HTTP | Defines how request and response messages are exchanged. |
| JSON | Defines one possible format for structured message content. |
| `Content-Type` | Describes the media type of content being sent in a message. |
| `Accept` | Communicates response media types the client is willing to receive. |
| Serialization | Converts an in-memory value into a transferable representation. |
| Parsing / deserialization | Converts received JSON text into an in-memory representation. |
| Validation | Checks whether the parsed data follows the API's expected schema and rules. |

JSON is not an HTTP protocol, and HTTP does not require every API to use JSON. An API may use HTML, plain text, images, binary data, XML, form data, or other media types.

![Where JSON fits in an HTTP API](../assets/07-json-in-http-apis/01-json-in-http-request-response-flow.png)

## 2. Where JSON appears in an HTTP message

JSON is commonly carried in the **message body**. It is not itself an HTTP header.

A request can contain JSON:

```http
POST /products HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "name": "Keyboard",
  "price": 49.99,
  "in_stock": true
}
```

A response can also contain JSON:

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /products/42

{
  "id": 42,
  "name": "Keyboard",
  "price": 49.99,
  "in_stock": true
}
```

The request and response both follow the HTTP message model: start line, header fields, blank line, and optional content. HTTP/2 and HTTP/3 use different wire framing, but the same HTTP semantics.

![JSON HTTP request and response anatomy](../assets/07-json-in-http-apis/02-json-http-message-anatomy.png)

### What belongs where?

- **Method:** the intended operation, such as `POST`.
- **Request target:** the resource path, such as `/products`.
- **Headers:** metadata and preferences, such as `Content-Type` and `Accept`.
- **Blank line:** separates the HTTP/1.1 header section from content.
- **Request body:** JSON data submitted by the client.
- **Response status:** communicates the HTTP result, such as `201 Created`.
- **Response body:** JSON data returned by the server, when content is present.

Not every request or response has a body. For example, a `GET` commonly retrieves a representation without sending a request body; a `204 No Content` response has no response content.

Related chapter: [HTTP Request and Response](../02-http-request-response/README.md).

## 3. `Content-Type` vs. `Accept`

These headers are easy to confuse, but they have different jobs.

### `Content-Type`

`Content-Type` describes the media type of the content enclosed in the message.

For JSON:

```http
Content-Type: application/json
```

It can appear in a request when the client sends JSON, and in a response when the server returns JSON.

### `Accept`

`Accept` communicates which response media types the client is willing to receive.

```http
Accept: application/json
```

The server can use this preference during content negotiation. The actual response format is described by the response's `Content-Type`.

![Content-Type versus Accept](../assets/07-json-in-http-apis/03-content-type-vs-accept.png)

| Header | Direction / role | Meaning |
|---|---|---|
| Request `Content-Type` | Client → server | The request content is JSON. |
| Request `Accept` | Client → server | The client can accept a JSON response. |
| Response `Content-Type` | Server → client | The returned representation is JSON. |

**Important:** `Content-Type` does not mean “the format I want.” It describes the content actually being sent. `Accept` expresses a response preference.

The registered media type for JSON is `application/json`. For interoperable JSON exchanged between systems, RFC 8259 specifies UTF-8 encoding. A `charset` parameter is not required for `application/json`; use the media type as `application/json`.

Related chapter: [HTTP Headers](../05-http-headers/README.md), especially its content-negotiation section.

## 4. JSON request and response lifecycle

A typical request/response exchange works like this:

1. The client creates application data.
2. The client serializes that data into JSON text.
3. The HTTP client places the JSON representation in the request body and identifies it using `Content-Type: application/json`.
4. The server receives the HTTP message and reads its content.
5. The server parses the JSON text into an in-memory data structure.
6. The application validates the data against its expected fields, types, and business rules.
7. The server processes the operation.
8. The server may serialize a result as JSON and return it in the response body.

The response may also contain a non-JSON representation or no content at all, depending on the API contract and HTTP status.

![JSON parsing versus API validation](../assets/07-json-in-http-apis/04-json-parsing-vs-api-validation.png)

### Parsing is not validation

These are separate checks:

- **JSON parsing:** Is the body syntactically valid JSON?
- **API validation:** Does the parsed value have the fields, types, ranges, and structure expected by this endpoint?
- **Business validation:** Is the requested operation allowed in the current application state?

For example, this is valid JSON:

```json
{
  "name": "Keyboard",
  "price": -10
}
```

But an API may reject it because the price must be positive. JSON syntax alone cannot determine that business rule.

The exact error status and response structure are defined by the API contract. Common choices include `400 Bad Request` or `422 Unprocessable Content`, but do not assume every API uses the same choice.

## 5. JSON structure in an API payload

An API payload commonly uses a JSON object to represent one resource, or a JSON array to represent a collection.

Example object:

```json
{
  "id": 42,
  "name": "Keyboard",
  "price": 49.99,
  "in_stock": true,
  "tags": ["wireless", "peripheral"],
  "supplier": {
    "name": "Example Supplies",
    "country": "IN"
  }
}
```

Example collection:

```json
[
  {
    "id": 42,
    "name": "Keyboard"
  },
  {
    "id": 43,
    "name": "Mouse"
  }
]
```

At this level, recognize the basic JSON values:

| JSON value | Example |
|---|---|
| Object | `{ "id": 42 }` |
| Array | `[ "wireless", "peripheral" ]` |
| String | `"Keyboard"` |
| Number | `49.99` |
| Boolean | `true` |
| Null | `null` |

Detailed JSON grammar, Python-to-JSON type mapping, nested access, custom conversion, and Pickle are covered in your [Python JSON & Serialization notes](https://github.com/Priya200227/python-learning/tree/main/11_json_%26_serialization).

### `null`, missing fields, and empty values

These are not interchangeable:

```json
{
  "middle_name": null,
  "nickname": "",
  "active": false
}
```

- `null` means the JSON value is explicitly null.
- `""` is an empty string.
- `false` is a Boolean value.
- An omitted field is not present in the object at all.

An API contract determines whether each field is required, optional, nullable, or has a default.

## 6. Sending JSON with Python `requests`

You do not need Java or Spring Boot to practice HTTP JSON exchange. Python's `requests` library can send JSON and parse JSON responses.

Install Requests if it is not already installed:

```bash
python -m pip install requests
```

### Send a JSON request

```python
import requests

url = "https://api.example.com/products"

payload = {
    "name": "Keyboard",
    "price": 49.99,
    "in_stock": True,
}

response = requests.post(
    url,
    json=payload,
    headers={"Accept": "application/json"},
    timeout=10,
)

print("Status:", response.status_code)
print("Response Content-Type:", response.headers.get("Content-Type"))

response.raise_for_status()

result = response.json()
print(result)
```

The `json=` argument tells Requests to encode the supplied Python value as JSON and set the JSON content type. This is the normal approach for sending a JSON body.

### `json=` vs. `data=`

| Argument | Typical use |
|---|---|
| `json=payload` | Send a Python object encoded as JSON. |
| `data=...` | Send raw content or form-encoded data, depending on what is supplied. |
| `files=...` | Send multipart file uploads. |

Do not use `data=payload` when you intend to send JSON unless you explicitly serialize it and set the correct content type. For normal JSON API requests, prefer `json=`.

### Read a JSON response

```python
import requests

response = requests.get(
    "https://api.example.com/products/42",
    headers={"Accept": "application/json"},
    timeout=10,
)

print("HTTP status:", response.status_code)

response.raise_for_status()

product = response.json()

print("Product:", product["name"])
print("Price:", product["price"])
```

`response.json()` parses the response body. It does **not** prove that the HTTP request succeeded. A server can return a JSON error body with a `4xx` or `5xx` status. Check the status separately using `raise_for_status()` or `status_code`.

Also, not every response contains JSON. For example, a `204 No Content` response has no content to decode as JSON. Check the response status and `Content-Type` before assuming that JSON is present.

![Python Requests JSON exchange](../assets/07-json-in-http-apis/05-python-requests-json-exchange.png)

Official reference: [Requests — Quickstart: JSON Response Content and POST Requests](https://docs.python-requests.org/en/latest/user/quickstart/).

## 7. Common HTTP and JSON response patterns

| Situation | Typical HTTP behaviour | What to understand |
|---|---|---|
| Resource retrieved | `200 OK` + representation | Response body may contain JSON. |
| Resource created | `201 Created` + representation or location | API may return the created resource and/or a `Location` header. |
| Request accepted for later processing | `202 Accepted` | Accepted does not mean the work is completed. |
| Successful operation with no content | `204 No Content` | Do not attempt to parse a JSON response body. |
| Invalid or malformed request | Often `400 Bad Request` | The API may return a JSON error representation. |
| Content understood but not processable | Sometimes `422 Unprocessable Content` | API-specific validation failure. |
| Server error | `5xx` | The body may be JSON, text, HTML, or absent. |

The HTTP status communicates the protocol-level outcome; the response body provides application-specific details if included.

For a standardized format for describing HTTP API errors, see [RFC 9457 — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html). An API is not required to use that format unless its contract says so.

Related chapter: [HTTP Status Codes](../04-http-status-codes/README.md).

## 8. JSON in HTTP vs. JSON files in Python

The same JSON format can be used for different purposes, but the surrounding mechanisms are different.

| JSON in a file | JSON in an HTTP API |
|---|---|
| Read or write a file on disk | Send or receive an HTTP message body |
| `json.dump()` / `json.load()` | HTTP client/server plus JSON encoder/parser |
| File path and file permissions matter | URL, method, headers, status and network behaviour matter |
| File may be read later | Message is exchanged between client and server |
| No HTTP status code is involved | HTTP response status communicates the request outcome |

This chapter focuses on the right-hand column. Use the Python repository for the left-hand column and for detailed serialization mechanics.

## 9. Common misconceptions

- **JSON is an HTTP protocol.** JSON is a data format; HTTP is the communication protocol.
- **Every HTTP API must use JSON.** APIs can use different media types.
- **`Accept` and `Content-Type` are interchangeable.** `Accept` expresses response preferences; `Content-Type` describes enclosed content.
- **JSON belongs in an HTTP header.** JSON payload data normally belongs in the message body; the header identifies its media type.
- **Valid JSON means valid API input.** Parsing checks syntax; API validation checks the contract and business rules.
- **A successful `response.json()` call means the HTTP request succeeded.** JSON decoding and HTTP status checking are separate.
- **Every response has a JSON body.** Some responses have no content or use another representation.
- **`json=` and `data=` mean the same thing in Requests.** They have different encoding behaviour.
- **JSON is automatically secure.** JSON is a representation format, not encryption, authentication or authorization.

## 10. Quick revision

1. What is the difference between HTTP and JSON?
2. Where does JSON normally appear in an HTTP message?
3. What is the difference between `Content-Type` and `Accept`?
4. What does `application/json` identify?
5. Why are JSON parsing and API validation separate?
6. What does Requests do when you pass `json=payload`?
7. Why should you check the HTTP status separately from calling `response.json()`?
8. Why should a client not assume that a `204 No Content` response contains JSON?

## References

### Standards

- [RFC 8259 — The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 9457 — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)
- [IANA — Media Types](https://www.iana.org/assignments/media-types/media-types.xhtml)

### Official Python and framework documentation

- [Python — `json` module](https://docs.python.org/3/library/json.html)
- [Requests — Quickstart](https://docs.python-requests.org/en/latest/user/quickstart/)
- [FastAPI — Request Body](https://fastapi.tiangolo.com/tutorial/body/)

### Related chapters in this learning path

- [HTTP Request and Response](../02-http-request-response/README.md)
- [HTTP Status Codes](../04-http-status-codes/README.md)
- [HTTP Headers](../05-http-headers/README.md)
- [URL, URI and Query Parameters](../06-url-uri-and-query-parameters/README.md)

### Related Python learning notes

- [Python Learning — 11. JSON & Serialization](https://github.com/Priya200227/python-learning/tree/main/11_json_%26_serialization)

---

← Previous [URL, URI and Query Parameters](../06-url-uri-and-query-parameters/README.md) · Next → [Cookies and Sessions](../08-cookies-and-sessions/README.md)

