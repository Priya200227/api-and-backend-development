# Path and Query Parameters in FastAPI

> [!NOTE]
> **Source:** CampusX - [Path & Query Params in FastAPI (Video 4)](https://youtu.be/VVVKEfhXCQ4?si=x-3PXZbFONyWrwfp)
>
> **Purpose:** Learn how FastAPI extracts dynamic path values to identify one resource and query-string values to refine a collection response. Use `Path()` and `Query()` to add parameter metadata and validation, and use `HTTPException` when a requested patient does not exist or a sorting option is invalid.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals) 

## 1. Why parameters are needed

The patient-management API first exposes `GET /view`, which returns all patient records. The next requirement is to let a client:

- Retrieve one specific patient by ID.
- Sort patient records by a selected field and order.

These are different needs, so the lesson introduces two parameter types.

| Parameter | Where it appears | Main purpose in this project |
|---|---|---|
| **Path parameter** | Inside the URL path | Identify one particular patient, such as `P01`. |
| **Query parameter** | After `?` in the URL | Refine a collection response, such as sorting by height or weight. |

## 2. Path parameters - identify one resource

A path parameter is a **dynamic segment of the URL path**. Its value identifies the resource the client wants.

For example:

```text
GET /patient/P01
GET /patient/P02
GET /patient/P05
```

The route template contains a placeholder, while the actual request supplies the value:

```python
@app.get("/patient/{patient_id}")
def view_patient(patient_id: str):
    ...
```

FastAPI takes the value from the path segment and passes it to the function parameter with the matching name. The tutorial uses `str` because the sample IDs look like `P001` and `P002`, not plain integers.

![Path parameter identifies a specific resource](../assets/03-path-and-query-parameters/01-path-vs-query-parameters.png)

### Retrieve a patient and handle a missing ID

The lesson loads the JSON data, checks whether the requested ID exists as a key, and returns that patient's record. If it does not exist, it raises an HTTP error:

```python
from fastapi import HTTPException

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str):
    data = load_data()

    if patient_id in data:
        return data[patient_id]

    raise HTTPException(
        status_code=404,
        detail="Patient not found"
    )
```

> [!IMPORTANT]
> Returning `{"error": "Patient not found"}` as an ordinary dictionary would normally still produce a successful response status such as `200 OK`. Raising `HTTPException(status_code=404, ...)` tells FastAPI to send a real `404 Not Found` response with the detail message.

## 3. `Path()` - metadata and validation for path parameters

FastAPI's `Path()` helper lets you add information and constraints to a path parameter. The lesson demonstrates:

- A title or description explaining what the value represents.
- An example such as `P01` to help API consumers.
- Numeric constraints such as `ge` / `le` when the parameter is numeric.
- String constraints such as minimum/maximum length and a regular-expression pattern when appropriate.

For new code, the current FastAPI documentation recommends using `Annotated` to attach `Path()` metadata while keeping the actual Python type visible:

```python
from typing import Annotated
from fastapi import Path

@app.get("/patient/{patient_id}")
def view_patient(
    patient_id: Annotated[
        str,
        Path(
            description="ID of the patient in the records",
            examples=["P01"]
        )
    ]
):
    ...
```

Path parameters are required because the path template itself requires that segment. The `Annotated` form above does not need a default value.

> [!NOTE]
> You may see the alternate style `patient_id: str = Path(..., description="...")` in tutorials. The `...` (Ellipsis) marks the parameter as required in that style. Prefer `Annotated` for new code when possible.

## 4. `HTTPException` - return an appropriate error response

The video uses `HTTPException` in two situations:

| Situation | Response status | Example detail |
|---|---:|---|
| Requested patient ID does not exist | `404 Not Found` | `Patient not found` |
| Unsupported sort field or order | `400 Bad Request` | `Invalid field` / `Invalid order` |

The key distinction is between returning an ordinary value and raising an HTTP error. Use `raise HTTPException(...)` when the request cannot be fulfilled and the client needs an error status.

## 5. Query parameters - refine a collection

Query parameters are key-value pairs appended after the `?` in a URL. Multiple parameters are separated by `&`.

The lesson builds a patient-sorting endpoint with two query parameters:

```text
GET /sort?sort_by=height&order=descending
```

- `sort_by` selects the field: `height`, `weight` or `bmi`.
- `order` selects `ascending` or `descending`.

The endpoint path remains `/sort`; the query values change how the collection is returned.

![Query parameters refine the sort operation](../assets/03-path-and-query-parameters/03-query-sorting-flow.png)

### Required vs optional query parameters

The tutorial makes `sort_by` required and gives `order` a default value of `ascending`, which makes `order` optional.

| Parameter | Declaration idea | Required? | Behaviour |
|---|---|---:|---|
| `sort_by` | No default value | Yes | Client must supply a field to sort by. |
| `order` | Default value is `"ascending"` | No | If omitted, ascending order is used. |

> [!IMPORTANT]
> Query parameters are **not automatically optional**. A query parameter is required when no default is provided. A default value (such as `"ascending"` or `None`) makes it optional. This is the precise rule to remember when writing FastAPI functions.

## 6. `Query()` - metadata, defaults and validation

`Query()` is the FastAPI helper for declaring additional information and validation rules for query parameters. It can provide:

- A default value (when using the non-`Annotated` style).
- Description, title and examples for generated documentation.
- String constraints such as `min_length`, `max_length` and `pattern`.
- Numeric constraints such as `gt`, `ge`, `lt` and `le` when the query parameter is numeric.

Recommended `Annotated` style for the tutorial's sorting parameters:

```python
from typing import Annotated
from fastapi import Query

@app.get("/sort")
def sort_patients(
    sort_by: Annotated[
        str,
        Query(description="Sort by height, weight or BMI")
    ],
    order: Annotated[
        str,
        Query(description="Sort in ascending or descending order")
    ] = "ascending"
):
    ...
```

The parameter's default belongs to the Python function signature when using `Annotated`; do not set a conflicting default inside `Query()` as well.

## 7. Validate allowed sorting choices

The lesson allows only three fields and two sort directions. It checks those values before sorting the data:

```python
from fastapi import HTTPException

valid_fields = {"height", "weight", "bmi"}
valid_orders = {"ascending", "descending"}

if sort_by not in valid_fields:
    raise HTTPException(
        status_code=400,
        detail=f"Invalid field. Choose from {sorted(valid_fields)}"
    )

if order not in valid_orders:
    raise HTTPException(
        status_code=400,
        detail="Invalid order. Choose ascending or descending"
    )

# The tutorial stores records in a dictionary keyed by patient ID.
records = list(load_data().values())
sorted_records = sorted(
    records,
    key=lambda patient: patient[sort_by],
    reverse=(order == "descending")
)
return sorted_records
```

The allow-list check is application logic: it ensures the client chooses a field and direction that the endpoint supports.

> [!NOTE]
> The tutorial deliberately raises `400` for unsupported field/order choices. FastAPI's automatic type/parameter validation is a separate mechanism and commonly returns `422` when a supplied value does not satisfy the declared type or validation constraints. Do not confuse the tutorial's manual allow-list error with automatic validation.

## 8. Path vs query parameters - quick comparison

| Question | Use a path parameter | Use a query parameter |
|---|---|---|
| Which patient? | `/patient/P01` | - |
| Which field should sort the collection? | - | `/sort?sort_by=height` |
| Ascending or descending? | - | `&order=descending` |
| Is it part of the route path? | Yes | No; it follows `?` |
| Is it required? | A path segment is required by the route | Depends on whether a default is declared |

Path and query parameters can be used together in the same path operation when the API design needs both.

![Path parameter identifies a specific resource](../assets/03-path-and-query-parameters/02-workflow.png)

## 9. Quick revision

- A path parameter is a dynamic path segment used to identify a specific resource.
- FastAPI matches the placeholder name with the function parameter name.
- The sample patient ID is a string (`P01`, `P002`), so the function parameter is typed as `str`.
- `Path()` adds documentation metadata and parameter constraints.
- `HTTPException` sends a deliberate HTTP error response; use `404` when a requested patient does not exist.
- Query parameters are key-value pairs after `?`, separated by `&`.
- `Query()` adds metadata, defaults and validation constraints.
- A query parameter is optional only when it has a default; the lesson's `sort_by` is required and `order` is optional with default `ascending`.
- The sorting example supports `height`, `weight`, `bmi` and `ascending` / `descending`.

## References

- [FastAPI - Path Parameters](https://fastapi.tiangolo.com/tutorial/path-params/)
- [FastAPI - Path Parameters and Numeric Validations](https://fastapi.tiangolo.com/tutorial/path-params-numeric-validations/)
- [FastAPI - Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
- [FastAPI - Query Parameters and String Validations](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/)
- [FastAPI - Handling Errors and `HTTPException`](https://fastapi.tiangolo.com/tutorial/handling-errors/)

---

**Back** [HTTP Methods in FastAPI](.../02-http-methods-in-fastapi/README.md) | **Next →** [POST Request and Request Body](../04-post-request-and-request-body/README.md)
