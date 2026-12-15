# Response Models - How does FastAPI use the response schema?

FastAPI's `response_model` parameter uses that schema to validate, serialize, and filter the response.

Now let's connect the concepts.

In FastAPI, we use the response_model parameter in the **endpoint decorator**.

``` python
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

FastAPI uses `PatientResponse` to validate and serialize the response. It also filters out fields that aren't part of the response model.

## What does the endpoint return internally? 

``` python
{
  "id": "123",
  "name": "Rahul",
  "age": 25,
  "city": "Bangalore",
  "internal_notes": "Follow-up required"
}
```
                |
                V
                
#### FastAPI applies `response_model=PatientResponse`
The response is validated and filtered against the schema
                |
                V

## What does the client receive?
``` json
{
  "id": "123",
  "name": "Rahul",
  "age": 25,
  "city": "Bangalore"
}
```

Here, `PatientResponse` is the schema, and `response_model` is the FastAPI parameter.










