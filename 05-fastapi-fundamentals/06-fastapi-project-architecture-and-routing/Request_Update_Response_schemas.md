# Request, Update and Response Schemas

Schemas define the structure of the data an API accepts or returns. In FastAPI, **Pydantic  models** are commonly used to define these schemas and validate incoming data.

A Patient Management API usually needs different schemas for creating a patient, updating a patient, and returning patient information. These operations have different data requirements, so using one schema for all of them is not always appropriate.

### 1. Request Schema - What data should the client send?

Suppose a client wants to create a new patient. The client sends the patient's name, age, and city:

``` python
{
    "name": "Rahul",
    "age": 25,
    "city": "Bangalore"
}
```

The client does not need to provide an ID if the server generates it.

Define a creation schema with `PatientCreate`:

``` python
from pydantic import BaseModel

class PatientCreate(BaseModel):
    name: str
    age: int
    city: str
```

`PatientCreate` describes the expected input when creating a patient. Pydantic validates the incoming data against the model.

### 2. Update Schema - What data can the client change?

Suppose the patient wants to change only their city. The client sends:

``` python
{
    "city": "Hyderabad"
}
```

We can define an update schema in which each field is optional:

``` python
class PatientUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    city: str | None = None
```

#### Why are the fields optional?

Because the client may want to update just one field instead of sending the entire patient record.

To get only the fields the client actually supplied, use:

``` python
update_data = patient.model_dump(exclude_unset=True)
```

`exclude_unset=True` excludes fields that were not provided in the request. This lets the update logic change only the submitted fields.

> [!IMPORTANT]
> - `PUT` generally represents replacing a resource.
> - `PATCH` generally represents partially modifying a resource.
>
> An update schema with optional fields is particularly useful 

### 3. Response Schema - What data should the API return?

Suppose the database contains this patient record:

``` json
{
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Rahul",
    "age": 25,
    "city": "Bangalore",
    "internal_notes": "Follow-up required"
}
```

You might not want to expose `internal_notes` to the API client. Define a response schema that contains only the fields the client should receive:

``` python
class PatientResponse(BaseModel):
    id: str
    name: str
    age: int
    city: str
```

`PatientResponse` describes the structure of the patient data returned by the API. Fields that are not part of this schema, such as `internal_notes`, are not part of the intended response contract.

## 4. Compare the three schemas

| Schema | Purpose | Example fields |
|---|---|---|
| `PatientCreate` | Validates data for creating a patient | `name`, `age`, `city` |
| `PatientUpdate` | Defines fields a client can update | Optional `name`, `age`, `city` |
| `PatientResponse` | Defines patient data returned by the API | `id`, `name`, `age`, `city` |

## Key takeaway

- **Request schema:** Defines the data the client must send to create a resource.
- **Update schema:** Defines the data the client may provide when changing a resource.
- **Response schema:** Defines the data structure the API returns to the client.

Using separate schemas gives the API clear input and output contracts. It also helps avoid accepting fields that clients should not control or exposing internal fields unintentionally.
