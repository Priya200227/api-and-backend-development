# Request, Update and Response Schemas

A schema defines what data an API accepts or returns. In FastAPI, we commonly use Pydantic models to define these schemas.

### A. Request Schema - What data should the client send?

Suppose a client wants to create a new patient. The client sends:

``` python
{
    "name": "Rahul",
    "age": 25,
    "city": "Bangalore"
}
```
We don't ask the client to provide an ID if the server generates it.

``` python
from pydantic import BaseModel

class PatientCreate(BaseModel):
    name: str
    age: int
    city: str
```
This defines the expected input when creating a patient.

### B. Update Schema - What data can the client change?

Suppose the patient wants to update only their city. The client sends:

``` python
{
    "city": "Hyderabad"
}
```

We can define an update schema:

``` python
class PatientUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    city: str | None = None
```

#### Why are the fields optional?

Because the client might want to update just one field instead of sending the entire patient record.

For a partial update, you can see:

``` python
update_data = patient.model_dump(exclude_unset=True)
```

`exclude_unset=True` keeps only the fields the client actually supplied.

> [!IMPORTANT]
>
> `PUT` generally represents replacing the resource.
> 
> `PATCH` generally represents partially modifying the resource.
> So this optional-field pattern is particularly useful with PATCH.

### C. Response Schema - What data should the API return?

Suppose your database contains:

``` python
{
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Rahul",
    "age": 25,
    "city": "Bangalore",
    "internal_notes": "Follow-up required"
}
```
You might not want to expose `internal_notes` to the client.

Define a response schema:

``` python
class PatientResponse(BaseModel):
    id: str
    name: str
    age: int
    city: str
```

This defines which fields should appear in the API response.
