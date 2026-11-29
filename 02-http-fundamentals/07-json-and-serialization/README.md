# 07. JSON and Serialization

![JSON serialization flow diagram](assets/json-serialization-flow.svg)
## 1. What is JSON?

**JSON (JavaScript Object Notation)** is a lightweight, text-based, language-independent data-interchange format. It is commonly used to exchange structured data between clients and servers.

JSON syntax is derived from JavaScript object-literal syntax, but JSON is a separate data format with its own rules.

## 2. JSON value types

JSON supports:

- String
- Number
- Boolean (`true` or `false`)
- Null (`null`)
- Object
- Array

Example:

```json
{
  "customer_id": 1042,
  "name": "Priya",
  "active": true,
  "credit_limit": 25000.50,
  "middle_name": null,
  "tags": ["analytics", "python"],
  "address": {
    "city": "Kurnool",
    "country": "India"
  }
}
```

JSON object member names must be strings. JSON does not define native date, binary, decimal, or undefined types; applications agree on conventions for representing such values.

## 3. What is serialization?

**Serialization** is the process of converting an in-memory data structure or object into a representation suitable for storage or transmission.

**Deserialization** is the reverse process: interpreting a representation and reconstructing data in a program.

```mermaid
flowchart LR
    A[In-memory object] -->|Serialize| B[JSON text]
    B -->|Transmit over HTTP| C[JSON text received]
    C -->|Deserialize / parse| D[In-memory object]
```

Serialization is a general concept. JSON is one possible serialization format.

## 4. JSON in an HTTP request

```http
POST /customers HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "name": "Priya",
  "active": true
}
```

`Content-Type: application/json` tells the recipient that the request content is JSON.

A response may also use JSON:

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": 1042,
  "name": "Priya",
  "active": true
}
```

## 5. JSON vs. Python objects

A Python dictionary is an in-memory Python object. JSON is a text format.

```python
import json

customer = {
    "id": 1042,
    "name": "Priya",
    "active": True
}

# Serialize Python data to a JSON string
json_text = json.dumps(customer)

# Deserialize JSON text to Python data
restored = json.loads(json_text)
```

Common Python mappings:

| Python value | JSON representation |
|---|---|
| `dict` | object |
| `list` | array |
| `str` | string |
| `int`, `float` | number (subject to JSON/interoperability constraints) |
| `True`, `False` | `true`, `false` |
| `None` | `null` |

Not every Python object can be serialized to JSON automatically. Custom classes, datetime objects, sets, decimals, and binary data need explicit conversion rules.

## 6. Syntax rules and pitfalls

- Strings use double quotes.
- Object keys must be strings.
- Commas separate members/elements; trailing commas are not valid JSON.
- JSON uses lowercase `true`, `false`, and `null`.
- Comments are not part of JSON syntax.
- JSON numbers have defined syntax; interoperable applications should be careful with very large integers and floating-point precision.

Invalid JSON:

```text
{
  'name': 'Priya', // single quotes and comment are invalid
}
```

Valid JSON:

```json
{
  "name": "Priya"
}
```

## 7. JSON Schema and validation

JSON defines syntax and value types, but it does not by itself define the business rules of an API.

For example, JSON can represent:

```json
{"quantity": -5}
```

The syntax is valid JSON, but an API may reject the value because quantity must be positive.

Validation may check:

- Required fields.
- Data types.
- Allowed values.
- String lengths and numeric ranges.
- Nested object structure.
- Business constraints.

JSON Schema is one technology for describing and validating JSON structure. Frameworks such as FastAPI commonly use Pydantic models for application-level data validation and schema generation.

## 8. JSON is not the only data format

| Format | Characteristics | Common contexts |
|---|---|---|
| JSON | Text-based, broadly supported | Web APIs |
| XML | Markup-based, namespaces and schemas | Document and enterprise integrations |
| Protocol Buffers | Compact binary serialization with schemas | gRPC and service communication |
| MessagePack | Compact binary representation of JSON-like data | Systems needing compact payloads |

Choose based on interoperability, schema needs, performance, tooling, and consumer support.

## 9. Common misconceptions

- **JSON is a JavaScript object.** JSON is a text data format; parsing produces language-specific values.
- **Serialization means encryption.** Serialization changes representation; it does not provide confidentiality.
- **Every valid JSON document is valid API input.** API validation adds schema and business constraints.
- **JSON supports comments and trailing commas.** Standard JSON does not.
- **JSON has a native date type.** It does not; APIs typically use agreed string formats such as ISO 8601.

## 10. Quick revision

1. What is the difference between JSON and serialization?
2. Name all six JSON value categories.
3. Why is `Content-Type: application/json` used?
4. Why can valid JSON still fail API validation?
5. What happens during deserialization?

## References

- [RFC 8259 — The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [ECMA-404 — The JSON Data Interchange Standard](https://ecma-international.org/publications-and-standards/standards/ecma-404/)
- [Python `json` module documentation](https://docs.python.org/3/library/json.html)
- [JSON Schema](https://json-schema.org/)

## Navigation

[← Previous: URL, URI and Query Parameters](../06-url-uri-and-query-parameters/README.md) · [HTTP Fundamentals](../README.md) · [Next: Cookies and Sessions →](../08-cookies-and-sessions/README.md)

