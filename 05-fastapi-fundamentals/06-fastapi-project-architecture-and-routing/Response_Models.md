# Response Models - How does FastAPI use the response schema?

FastAPI's `response_model` parameter tells FastAPI what structure an endpoint should return. It uses the specified Pydantic model to **validate, serialize, and filter** the response data.

In simple terms, the endpoint might work with more information internally than the API should send back to the client. The response model defines which fields belong in the public reponse.

---

## 1. Define the response schema

First, create a Pydantic model describing the data that the client is allowed to receive.

```python
from pydantic import BaseModel


class PatientResponse(BaseModel):
    id: str
    name: str
    age: int
    city: str
```

Notice that `PatientResponse` does not include `internal_notes`. That field is not part of the response structure defined by this schema.

## 2. Use `response_model` in the endpoint decorator

Pass the Pydantic model to the `response_model` parameter in the endpoint decorator:

``` python
from fastapi import FastAPI

app = FatAPI()

@app.get("/patients/{patient_id}", response_model=PatientResponse)
def get_patient(patient_id: str):
    return {
        "id": patient_id,
        "name": "Rahul",
        "age": 25,
        "city": "Bangalore",
        "internal_notes": "Follow-up required"
    }
```

The endpoint returns a dictionary containing five fields. However, the response schema defines only four fields.

## 3. What happens to the response? 

### data returned by the endpoint 

``` json
{
  "id": "123",
  "name": "Rahul",
  "age": 25,
  "city": "Bangalore",
  "internal_notes": "Follow-up required"
}
```
                
### FastAPI applies `response_model=PatientResponse`

FastAPI validates and serializes the returned data according to `PatientResponse`. Fields that are not part of the response model are excluded from the response by default.
               
```mermaid
flowchart TD
    A[Endpoint returns patient data] --> B[FastAPI applies response_model]
    B --> C[Validate and serialize using PatientResponse]
    C --> D[Filter fields not in the response model]
    D --> E[Send the response to the client]
```

### Data received by the client

``` json
{
  "id": "123",
  "name": "Rahul",
  "age": 25,
  "city": "Bangalore"
}
```

The `internal_notes` field is not included because it is not defined in `PatientResponse`.

---

## 4. Schema vs. `response_model`

These two terms are related, but they are not the same:

| Term | Meaning |
| --- | --- |
| `PatientResponse` | The Pydantic schema that defines the response data structure |
| `response_model` | The FastAPI parameter that tells an endpoint to use that schema for its response |

For example:

```python
@app.get("/patients/{patient_id}", response_model=PatientResponse)
```

Here, `PatientResponse` is the schema, and `response_model` is the FastAPI parameter.

## Key takeaway

**The endpoint can work with internal data, while `response_model` controls the structure of the response sent to the client.**

A response model can help prevent accidental exposure of fields that should not be part of the API response. It is not a replacement for authentication, authorization, or careful data handling.
