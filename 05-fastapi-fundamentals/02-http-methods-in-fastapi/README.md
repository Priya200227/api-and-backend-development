# HTTP Methods in FastAPI

> [!NOTE]
> **Source:** CampusX — *HTTP Methods in FastAPI | Video 3* (transcript supplied for this chapter).
>
> **Purpose:** Understand how the intention behind an API operation maps to an HTTP method, and how to register a matching path operation in FastAPI. Use the patient-management example to see how a backend exposes operations independently of the frontend application.

[← Back to FastAPI Fundamentals](../README.md)

## 1. Why HTTP methods matter in an API

A client does not only identify an endpoint; it also tells the server what kind of operation it wants to perform. The HTTP method communicates that intent.

The lesson introduces this through interactive software and a patient-management example. A doctor-facing application needs to create patient records, retrieve records, update existing information and delete records. The backend exposes API endpoints for those operations; the frontend application is outside the scope of this project.

The common CRUD mapping is:

| User intent | CRUD | Common HTTP method | FastAPI decorator |
|---|---|---|---|
| Create a resource | Create | `POST` | `@app.post()` |
| Retrieve information | Read | `GET` | `@app.get()` |
| Replace/update a resource | Update | `PUT` | `@app.put()` |
| Remove a resource | Delete | `DELETE` | `@app.delete()` |

> [!IMPORTANT]
> CRUD is a useful beginner-level mapping, not a claim that HTTP methods are database commands. `POST` means submit content for resource-specific processing; creating a resource is common, but not its only use. The video itself demonstrates a login form submission that sends a `POST` request.

## 2. The patient-management project

The project models a simple backend for a clinic. A doctor should be able to:

- Create a new patient record.
- View all patient records.
- View one patient by ID.
- Update an existing patient's information.
- Delete a patient record.

The sample profile may contain basic attributes such as name, city, age, gender, height, weight and BMI. The lesson keeps the initial implementation small and uses a `patients.json` file as a simple learning data store instead of a database.

### Project scope shown in Video 3

The transcript introduces the full CRUD requirement, but the code demonstration in this video implements the **read-all** operation first:

| Operation | Method | Demonstrated in Video 3? |
|---|---|---|
| View all patients | `GET` | Yes — `GET /view` |
| View one patient | `GET` | Introduced as the next requirement; implemented in the following lesson. |
| Create a patient | `POST` | Project requirement / planned operation. |
| Update a patient | `PUT` | Project requirement / planned operation. |
| Delete a patient | `DELETE` | Project requirement / planned operation. |

The exact future route paths for create, update and delete are not established in this transcript, so they are intentionally not invented here.

## 3. Registering an HTTP method in FastAPI

FastAPI provides a decorator for each path operation. The decorator combines the HTTP method with the path and connects that combination to a Python function.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/view")
def view():
    data = load_data()
    return data
```

In this example:

- `@app.get("/view")` registers a `GET` operation at `/view`.
- `view()` is the function FastAPI calls when a matching request arrives.
- `load_data()` is a helper that reads the sample records from the JSON file.
- Returning the Python dictionary/list lets FastAPI create the HTTP response.

The corresponding endpoint is:

```text
GET http://127.0.0.1:8000/view
```

> [!NOTE]
> A path operation is selected by **both** the HTTP method and the path. `GET /view` and `POST /view` are different operations, even though the path is the same.

## 4. How the video checks HTTP methods in the browser

The lesson demonstrates that a browser action produces an HTTP request and that the request method can be inspected:

1. Open the website in a browser.
2. Open Developer Tools and select the **Network** tab.
3. Perform an action, such as opening a page or submitting a login form.
4. Select the corresponding network request.
5. Inspect **Request Method** and **Request URL**.

The video uses examples such as a page/store retrieval producing `GET` and a login form submission producing `POST`. This is a useful way to observe actual HTTP traffic instead of guessing the method from the user-interface action.

![Inspecting HTTP methods in browser DevTools](../assets/02-http-methods-in-fastapi/02-inspect-http-methods-in-devtools.svg)

## 5. CRUD and FastAPI at a glance

![CRUD intent mapped to FastAPI path-operation decorators](../assets/02-http-methods-in-fastapi/01-crud-to-fastapi-methods.svg)

The full meaning of GET, POST, PUT and DELETE—including safety and idempotency—was covered in the earlier HTTP and REST sections. This chapter focuses on using those methods when implementing FastAPI routes.

- [HTTP Methods — HTTP Fundamentals](../../02-http-fundamentals/03-http-methods/README.md)
- [HTTP Methods and CRUD Semantics — REST API Fundamentals](../../03-rest-api-fundamentals/04-http-methods-and-crud-semantics/README.md)

## 6. Important limitations of the tutorial's storage approach

The JSON file is used to make the first CRUD workflow easy to see. It should not be treated as a production database:

- Concurrent writes can overwrite one another or corrupt data if file access is not coordinated.
- There are no database transactions, indexes or relational constraints.
- The file is not suitable for storing real medical records.

We will replace this learning storage with a proper database when database integration is covered later.

## 7. Quick revision

- The HTTP method communicates the operation the client intends to perform.
- CRUD is commonly mapped to POST, GET, PUT and DELETE.
- FastAPI registers method/path combinations using decorators such as `@app.get()` and `@app.post()`.
- Video 3 implements `GET /view` to return all patient records from the sample JSON file.
- Browser DevTools → Network lets you inspect the method and URL of real requests.
- The patient-management application is a backend API; building its frontend is not part of this exercise.

## References

### CampusX lesson

- CampusX — *HTTP Methods in FastAPI | Video 3* (transcript supplied for this chapter; see the [FastAPI playlist](https://youtube.com/playlist?list=PLKnIA16_RmvZ41tjbKB2ZnwchfniNsMuQ)).

### Official documentation

- [FastAPI — First Steps and Path Operation Functions](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [FastAPI — Response Status Code](https://fastapi.tiangolo.com/tutorial/response-status-code/)
- [MDN — HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)

---

**Next →** [Path and Query Parameters](../03-path-and-query-parameters/README.md)

