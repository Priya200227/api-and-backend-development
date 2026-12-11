# PUT and DELETE in FastAPI

> [!NOTE]
> **Source:** CampusX - [PUT & DELETE in FastAPI (Video 6)](https://youtu.be/XVu22pTwWE8?si=t_qr8A7DFsKjeRnw)
>
> **Purpose:** Complete the patient-management API's CRUD workflow by updating selected fields of an existing patient and deleting a patient record. Understand optional Pydantic fields, path parameters, request bodies, dictionary updates, and recalculation of computed fields.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals)

## 1. Recap: completing CRUD

The patient-management API now supports the four CRUD operations:

| CRUD operation | HTTP method | Endpoint in this project | Purpose |
|---|---|---|---|
| Create | `POST` | `/create` | Add a new patient. |
| Read | `GET` | `/view`, `/patient/{patient_id}`, `/sort` | Retrieve patient records. |
| Update | `PUT` | `/edit/{patient_id}` | Update an existing patient's information. |
| Delete | `DELETE` | `/delete/{patient_id}` | Remove a patient record. |

Video 6 implements the two remaining operations: **Update** and **Delete**.

## 2. Update endpoint: what does the client send?

To update one patient, the client sends two pieces of information:

1. **Patient ID in the URL path:** identifies the patient that should be updated.
2. **Request body:** contains the new values for the fields the client wants to change.

For example, to update the city and weight of patient `P004`:

```http
PUT /edit/P004
Content-Type: application/json
```

Request body:

```json
{
  "city": "Mumbai",
  "weight": 90
}
```

The client does not have to send every patient field in this tutorial's update workflow. The name, age, gender and height should remain as they were.

## 3. Why create a separate Pydantic model for updates?

The original `Patient` model is used when creating a patient. Its input fields are required because a new patient record needs all of those values.

That model is not suitable for a partial update: the client may send only `city`, only `weight`, or a few other fields.

The video therefore creates a second Pydantic model called `PatientUpdate`. It contains the editable fields, but each field has a default value of `None`.

```python
from typing import Annotated, Literal, Optional
from pydantic import BaseModel, Field


class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None)]
    gender: Annotated[
        Optional[Literal["Male", "Female", "Other"]],
        Field(default=None)
    ]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]
```

The `id` is not included in `PatientUpdate` because the endpoint receives it as a path parameter. The computed fields `bmi` and `verdict` are also not included because the server recalculates them from height and weight.

### Why use Optional and a default of None?

A field such as:

```python
city: Optional[str] = None
```

can be omitted from the incoming request body. If the client sends no `city`, the model supplies the default value `None`.

This lets one model accept requests that contain different subsets of fields.

## 4. Build the PUT endpoint

The tutorial registers the update endpoint using `@app.put('/edit/{patient_id}')`.

```python
@app.put("/edit/{patient_id}")
def update_patient(
    patient_id: str,
    patient_update: PatientUpdate
):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    existing_patient_info = data[patient_id]

    updated_patient_info = patient_update.model_dump(
        exclude_unset=True
    )

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    existing_patient_info["id"] = patient_id
    patient_obj = Patient(**existing_patient_info)

    existing_patient_info = patient_obj.model_dump(
        exclude=["id"]
    )

    data[patient_id] = existing_patient_info
    save_data(data)

    return JSONResponse(
        status_code=200,
        content={"message": "Patient updated successfully"}
    )
```

The endpoint has two inputs:

- `patient_id: str` comes from the URL path.
- `patient_update: PatientUpdate` comes from the JSON request body and is validated by Pydantic.

## 5. Understand `model_dump(exclude_unset=True)`

This is the most important detail in the update logic.

Suppose the client sends only:

```json
{
  "city": "Mumbai",
  "weight": 90
}
```

The `PatientUpdate` model has other fields too, but they were not supplied by the client. Calling:

```python
updated_patient_info = patient_update.model_dump(
    exclude_unset=True
)
```

produces a dictionary containing only the fields that were explicitly included in the request:

```python
{
    "city": "Mumbai",
    "weight": 90
}
```

That is why the code uses `exclude_unset=True`. A regular `model_dump()` would also include the omitted model fields with their default `None` values, which is not what this update loop wants.

### Merge the new values with the existing record

The existing record contains all patient fields. The update dictionary contains only the supplied changes.

```python
for key, value in updated_patient_info.items():
    existing_patient_info[key] = value
```

For the example above, the city and weight are replaced while the other existing values remain unchanged.

## 6. Recalculate BMI and verdict after an update

Updating height or weight can change a patient's BMI. A changed BMI can also change the verdict. The stored computed values must therefore be recalculated after an update.

The existing JSON dictionary does not contain the patient ID inside the patient's value; the ID is the dictionary key. But the `Patient` model requires an `id` field.

The tutorial adds the path parameter value back into the dictionary before rebuilding the Pydantic object:

```python
existing_patient_info["id"] = patient_id
patient_obj = Patient(**existing_patient_info)
```

When the `Patient` object is created:

1. Pydantic validates the merged patient data again.
2. The `bmi` computed field is recalculated using the current height and weight.
3. The `verdict` computed field is recalculated using the new BMI.

Then the object is converted back to a dictionary:

```python
existing_patient_info = patient_obj.model_dump(
    exclude=["id"]
)
```

The ID is excluded because it remains the key in the outer patient dictionary. Finally, the updated record is put back into `data` and saved:

```python
data[patient_id] = existing_patient_info
save_data(data)
```

### Update flow at a glance

```mermaid
flowchart TD
    A["PUT /edit/{patient_id}"] --> B["Read patient ID and request body"]
    B --> C["Validate body with PatientUpdate"]
    C --> D["Load patients.json"]
    D --> E{"Does patient ID exist?"}
    E -- "No" --> F["Return 404 Patient not found"]
    E -- "Yes" --> G["Keep only explicitly supplied fields"]
    G --> H["Merge changes into existing patient"]
    H --> I["Add patient ID back to the dictionary"]
    I --> J["Create Patient Pydantic object"]
    J --> K["Revalidate and recalculate BMI and verdict"]
    K --> L["Convert to dictionary and exclude ID"]
    L --> M["Save updated JSON data"]
    M --> N["Return 200 Patient updated successfully"]
```

## 7. Test the PUT endpoint

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Find `PUT /edit/{patient_id}`, select **Try it out**, and enter a patient ID and request body.

### Test A: update two fields

Path parameter:

```text
patient_id = P004
```

Request body:

```json
{
  "city": "Mumbai",
  "weight": 90
}
```

Expected behaviour:

- City changes to Mumbai.
- Weight changes to 90.
- Name, age, gender and height remain unchanged.
- BMI and verdict are recalculated from the updated height and weight.
- Response status is `200` with `Patient updated successfully`.

### Test B: update only one field

Use the same endpoint but send:

```json
{
  "name": "Ananya Verma"
}
```

Only the name should change. The other fields should remain unchanged.

### Test C: use a patient ID that does not exist

Send a request for an unknown ID such as `P010`. The endpoint should return:

```json
{
  "detail": "Patient not found"
}
```

with status `404`.

## 8. Delete endpoint: remove a patient

The delete endpoint needs only one input: the patient ID. The ID is supplied as a path parameter, so the client does not need to send a request body.

Example:

```http
DELETE /delete/P006
```

The process is:

1. Load all patient records from `patients.json`.
2. Check whether the requested patient ID exists.
3. If the ID does not exist, raise a `404 Not Found` error.
4. If it exists, delete that key from the dictionary.
5. Save the updated dictionary to the JSON file.
6. Return a confirmation response.

### DELETE endpoint code

```python
@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    del data[patient_id]
    save_data(data)

    return JSONResponse(
        status_code=200,
        content={"message": "Patient deleted successfully"}
    )
```

The statement `del data[patient_id]` removes the patient record associated with that dictionary key.

## 9. Test the DELETE endpoint

In Swagger UI, find `DELETE /delete/{patient_id}`.

### Test A: delete an existing patient

Send:

```text
patient_id = P006
```

Expected response:

```json
{
  "message": "Patient deleted successfully"
}
```

The tutorial returns status `200`. Check `GET /view` afterwards to confirm that the patient is no longer present.

### Test B: delete a patient that does not exist

Send an unknown ID such as `P010`. The endpoint should return status `404` with the detail `Patient not found`.

## 10. PUT and DELETE: quick comparison

| Detail | PUT update endpoint | DELETE endpoint |
|---|---|---|
| FastAPI decorator | `@app.put()` | `@app.delete()` |
| Route | `/edit/{patient_id}` | `/delete/{patient_id}` |
| Path parameter | Patient ID | Patient ID |
| Request body | Yes, `PatientUpdate` | No |
| Main operation | Merge supplied changes into an existing patient | Remove the patient dictionary entry |
| Missing patient | `404` | `404` |
| Success status in the tutorial | `200` | `200` |

## 11. Important API design and code-review notes

### PUT versus PATCH

The video uses **PUT** with an optional-field model to update only the fields supplied by the client. This is the implementation used in this learning project.

Be aware of the HTTP standard distinction: **PUT** is defined as replacing the target resource with the enclosed representation, while **PATCH** is designed to apply partial modifications. For a production API that intentionally accepts only changed fields, consider using `PATCH` or redesigning the PUT request to represent the complete resource. See [RFC 9110 - PUT](https://www.rfc-editor.org/rfc/rfc9110.html#name-put) and [RFC 5789 - PATCH](https://www.rfc-editor.org/rfc/rfc5789.html).

### `exclude_unset` is not the same as `exclude_none`

- `exclude_unset=True` removes fields that were not provided in the request.
- `exclude_none=True` removes fields whose value is `None`.

The tutorial needs `exclude_unset=True` so that omitted fields do not overwrite existing values with `None`.

### BMI verdict boundaries in the supplied code

The uploaded script uses conditions ending at `24.9` and `29.9`. That leaves gaps between those values and the next category boundary. The repository version uses continuous thresholds (`< 18.5`, `< 25`, `< 30`, otherwise obesity) so every positive BMI value falls into one category. These are simplified educational categories, not a clinical diagnosis.

### Existing sort endpoint

The uploaded script sets `reverse=True` when `order == "asc"`. Python's `sorted(..., reverse=True)` sorts in descending order. The repository version changes this to `reverse=(order == "desc")` so the `asc` and `desc` query options behave as their names indicate.

### JSON file storage

This project uses a JSON file as a learning store. It is not suitable for concurrent production writes or real patient records. A production system needs an appropriate database, access control, auditability, and careful handling of sensitive medical data.

## 12. Quick revision

- The update endpoint receives a patient ID through a path parameter and changed values through a request body.
- A separate `PatientUpdate` model makes update fields optional.
- `model_dump(exclude_unset=True)` extracts only fields explicitly supplied by the client.
- Merge the new values into the existing patient record instead of replacing omitted values.
- Rebuild a `Patient` Pydantic object so the complete record is validated and computed fields are recalculated.
- Save the updated patient dictionary and return a success response.
- The delete endpoint needs only a patient ID, removes that entry from the dictionary and saves the file.
- Return `404` when the requested patient does not exist.
- Know the difference between the tutorial's partial-update use of PUT and the standard role of PATCH.

---

**Code:** [put_and_delete.py](./put_and_delete.py)

**Previous →** [POST Request and Request Body](../04-post-request-and-request-body/README.md)

**Next →** [FastAPI Project Architecture and Routing](../06-fastapi-project-architecture-and-routing/README.md)
