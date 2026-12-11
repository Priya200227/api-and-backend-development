# POST Request and Request Body in FastAPI

> [!NOTE]
> **Source:** CampusX - [Post Request and Request Body (Video 5)](https://youtu.be/sw8V7mLl3OI?si=XJIHF_FEC0ZynhiK)
>
> **Purpose:** Understand how a client sends structured data to a FastAPI endpoint using an HTTP POST request, how FastAPI validates that request body with a Pydantic model, and how the API stores a new patient record in the JSON file.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals)

> [!IMPORTANT]
> **Prerequisite:** The video expects you to understand Pydantic first, especially `BaseModel` and model fields. Review [Pydantic fundamentals](https://github.com/Priya200227/python-learning/tree/main/10_pydantic) before studying this request-body workflow if those concepts are unfamiliar.

## 1. Recap: where this lesson fits

The patient-management API has been built incrementally:

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | `GET` | Return a welcome message. |
| `/about` | `GET` | Describe the API. |
| `/view` | `GET` | Return all patient records. |
| `/patient/{patient_id}` | `GET` | Return one patient using a path parameter. |
| `/sort` | `GET` | Sort patient records using query parameters. |
| `/create` | `POST` | Create and store a new patient record. |

The earlier endpoints mainly retrieve information. This lesson adds the **Create** part of CRUD.

## 2. Why use a POST request?

A client sends an HTTP request to an API endpoint. The method communicates the kind of operation the client wants to perform.

- **GET** is used in the earlier lessons to retrieve information from the server.
- **POST** is used here because the client is submitting information so that the server can create a new patient record.
- **PUT** is also relevant to request bodies because updating a patient requires the client to send the new information to the server.

For this lesson, the client sends a `POST` request to `/create`.

## 3. What is a request body?

A **request body** is the part of an HTTP request that carries data from the client to the server. It is commonly used with methods such as POST and PUT to transmit structured data, such as JSON or XML.

In the patient-management example, the client sends the new patient's details in JSON format. The request body contains fields such as the patient's ID, name, city, age, gender, height and weight.

Example request body:

```json
{
  "id": "P006",
  "name": "Rahul Gupta",
  "city": "Hyderabad",
  "age": 19,
  "gender": "Male",
  "height": 1.74,
  "weight": 55
}
```

Notice that **BMI and verdict are not sent by the client**. The API calculates those fields from height and weight.

## 4. The three-step creation workflow

The lesson builds the endpoint around three steps:

1. **Receive the data:** The client sends a POST request with the new patient's JSON data in the request body.
2. **Validate the data:** FastAPI passes the request body to the Pydantic `Patient` model. The model checks the fields and their constraints. Invalid data is rejected.
3. **Store the record:** When validation succeeds, the endpoint checks for a duplicate patient ID, adds the new patient to the existing data and saves the updated dictionary to `patients.json`.


## 5. Create a Pydantic model for the request body

The video uses Pydantic because the incoming data must be checked before it is stored. A Pydantic model describes the fields the API expects and the rules those fields must satisfy.

The supplied `Patient` model defines these input fields:

| Field | Type / rule | Sent by client? |
|---|---|---:|
| `id` | String; patient identifier | Yes |
| `name` | String | Yes |
| `city` | String | Yes |
| `age` | Integer; greater than 0 and less than 120 | Yes |
| `gender` | `Male`, `Female` or `Other` | Yes |
| `height` | Float; greater than 0, in metres | Yes |
| `weight` | Float; greater than 0, in kilograms | Yes |
| `bmi` | Computed from weight / height² | No |
| `verdict` | Computed from BMI | No |

The input fields are required because the model does not provide default values for them.

### Model structure

The following is the structure used in the supplied code:

```python
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal


class Patient(BaseModel):
    id: Annotated[str, Field(..., description="ID of the patient")]
    name: Annotated[str, Field(..., description="Name of the patient")]
    city: Annotated[str, Field(..., description="City where the patient is living")]
    age: Annotated[int, Field(..., gt=0, lt=120)]
    gender: Annotated[Literal["Male", "Female", "Other"], Field(...)]
    height: Annotated[float, Field(..., gt=0)]
    weight: Annotated[float, Field(..., gt=0)]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal weight"
        elif self.bmi < 30:
            return "Overweight"
        return "Obesity"
```

### What the model does

- `BaseModel` makes `Patient` a Pydantic model.
- `Annotated` attaches validation and documentation metadata to the Python type.
- `Field()` describes fields and adds constraints such as `gt=0` and `lt=120`.
- `Literal` restricts gender to the three listed values.
- `computed_field` exposes calculated properties such as BMI and verdict in the serialized model output.

The computed fields are derived from the validated height and weight. The client does not need to supply them in the request body.

## 6. Build the POST endpoint

FastAPI uses `@app.post()` to register a POST path operation. In the function signature, the parameter is typed as `Patient`:

```python
@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()

    # Reject an ID that is already used by another patient.
    if patient.id in data:
        raise HTTPException(
            status_code=400,
            detail="Patient already exists"
        )

    # Convert the Pydantic model into a dictionary.
    # Keep the ID as the dictionary key rather than repeating it in the value.
    data[patient.id] = patient.model_dump(exclude=["id"])

    # Persist the updated patient dictionary.
    save_data(data)

    return JSONResponse(
        status_code=201,
        content={"message": "Patient created successfully"}
    )
```

### How FastAPI receives the request body

The important part is the function parameter:

```python
def create_patient(patient: Patient):
```

Because the parameter is declared as a Pydantic model, FastAPI reads the incoming JSON request body and validates it using `Patient`. You do not have to manually parse the JSON body and manually construct a `Patient` object inside the endpoint.

If the request body does not satisfy the model's expected fields or constraints, validation fails and the endpoint does not proceed with saving that record.

## 7. Check for duplicate patient IDs

The JSON file stores patients in a dictionary where the patient ID is the key:

```python
{
    "P001": {
        "name": "Ananya Verma",
        "city": "Guwahati"
    }
}
```

Before inserting a new record, the endpoint checks:

```python
if patient.id in data:
    raise HTTPException(
        status_code=400,
        detail="Patient already exists"
    )
```

If the ID is already present, the API returns a `400 Bad Request` error rather than overwriting the existing patient.

## 8. Convert the Pydantic model and save the data

The existing JSON content is loaded as a Python dictionary by `load_data()`. The newly validated request is a Pydantic object, so the endpoint converts it into a dictionary before adding it to the existing data.

```python
data[patient.id] = patient.model_dump(exclude=["id"])
```

- `model_dump()` converts the Pydantic model into a Python dictionary.
- `exclude=["id"]` removes the ID from the dictionary value because the same ID is already used as the key.
- The computed fields are included in the model's serialized output.

The helper function writes the updated dictionary back to the JSON file:

```python
def save_data(data):
    with open("patients.json", "w") as file:
        json.dump(data, file)
```

The `"w"` mode opens the file for writing, replacing its previous contents with the updated data.

## 9. Return a successful creation response

After saving the data, the endpoint returns a JSON response:

```python
return JSONResponse(
    status_code=201,
    content={"message": "Patient created successfully"}
)
```

The status code is **201 Created**, indicating that the request successfully created a resource. The response body contains a confirmation message.

## 10. Test the endpoint using Swagger UI

With the FastAPI server running, open:

```text
http://127.0.0.1:8000/docs
```

1. Find `POST /create`.
2. Select **Try it out**.
3. Enter a request body containing all required fields.
4. Select **Execute**.
5. Check the response status and message.
6. Open `GET /view` to verify that the new patient was saved and that BMI and verdict were calculated.

### Expected outcomes from the video

| Test | Expected result |
|---|---|
| Submit an ID that already exists | `400` with `Patient already exists` |
| Submit a new valid patient such as `P006` | `201` with `Patient created successfully` |
| Retrieve all records after creation | The new patient appears with calculated BMI and verdict |

## 11. Important notes from reviewing the supplied code

- The uploaded script names the endpoint parameter `pateint`. This spelling is valid Python because the name is used consistently, but `patient` is clearer.
- The transcript says BMI should be rounded to two decimal places, while the supplied `bmi` property returns the unrounded calculation. To match the narration, use `return round(bmi, 2)`.
- The transcript describes the verdict boundaries as under 18.5, below 25, below 30, and 30 or above. The supplied script uses `< 24.9` and `< 29.9`, leaving boundary ranges that fall through to the final `Obesity` branch. The model snippet above uses the narrated boundaries to avoid those gaps.

The JSON file is a simple learning store for this exercise. It is not a production database and should not be used to store real patient records.

## 12. Quick revision

- Use **POST** when the client submits data for the server to create a resource.
- A **request body** carries data from the client to the server, commonly as JSON.
- A Pydantic model defines the expected fields and validates the incoming body.
- FastAPI uses the type annotation `patient: Patient` to bind and validate the request body.
- Computed fields can derive BMI and verdict from height and weight.
- Check for duplicate IDs before inserting a new record.
- Use `model_dump(exclude=["id"])` to convert the Pydantic object while keeping the ID as the dictionary key.
- Save the updated data and return `201 Created` after successful creation.

---

**Code:** [post_request.py](./post_request.py)

**Next →** [PUT and DELETE in FastAPI](../05-put-and-delete-in-fastapi/README.md)
