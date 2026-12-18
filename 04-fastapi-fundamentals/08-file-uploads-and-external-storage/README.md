# File Uploads and External Storage in FastAPI

> [!NOTE]
> **Source:** Tech With Tim - [FastAPI Photo/Video Sharing project](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
>
> **Purpose:** Understand how FastAPI receives files and form fields, how multipart requests work, how the tutorial stages uploaded files using Python's temporary-file utilities, and how it uploads media to ImageKit while storing media metadata in a database.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/04-fastapi-fundamentals)

## 1. Why file uploads are different from JSON requests

A JSON request body is suitable for structured text data. Uploading a file uses a different body encoding, commonly `multipart/form-data`.

The Tech With Tim endpoint receives both a file and a caption:

```python
@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    caption: str = Form("")
):
    ...
```

| Parameter | Meaning |
|---|---|
| `UploadFile` | File-like upload object exposed by FastAPI. |
| `File(...)` | Declares a required file field. |
| `Form("")` | Receives a form field; empty string is the default caption. |

A JSON body cannot be sent alongside form/file fields as a second independent body in the same request. The request body is multipart form data.

## 2. UploadFile and File

The tutorial uses `UploadFile` rather than declaring the file as a raw `bytes` parameter.

`UploadFile` exposes information such as:

- `filename`
- `content_type`
- `file` – a file-like object
- Async read/seek/close methods

It is useful for file uploads because it uses a spooled temporary file rather than requiring the application to hold the entire upload as a bytes object in memory.

A simplified endpoint:

```python
from fastapi import FastAPI, File, UploadFile

app = FastAPI()

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "content_type": file.content_type
    }
```

FastAPI's file upload support requires `python-multipart` because files are sent as form data.

## 3. Form fields and multipart requests

The project receives a caption with:

```python
caption: str = Form("")
```

The client sends both parts in one multipart request:

- `file`: the uploaded image or video.
- `caption`: text describing the media.

The Streamlit client uses:

```python
files = {
    "file": (
        uploaded_file.name,
        uploaded_file.getvalue(),
        uploaded_file.type
    )
}

data = {"caption": caption}

response = requests.post(
    "http://localhost:8000/upload",
    files=files,
    data=data,
    headers=get_headers()
)
```

The `files` argument sends the file part; `data` sends the form field. The HTTP client constructs the multipart request.

## 4. Why use shutil, tempfile, os and uuid?

The Tech With Tim endpoint copies the uploaded file to a named temporary file before sending it to ImageKit.

### A. tempfile – create a temporary file

```python
with tempfile.NamedTemporaryFile(
    delete=False,
    suffix=os.path.splitext(file.filename)[1]
) as temp_file:
    temp_file_path = temp_file.name
    shutil.copyfileobj(file.file, temp_file)
```

- `NamedTemporaryFile()` creates a temporary file with a filesystem path.
- `delete=False` keeps the file after the context manager closes it.
- `temp_file.name` stores its path for later use.
- `os.path.splitext()` extracts the file extension from the uploaded filename.

### B. shutil – copy file contents

```python
shutil.copyfileobj(file.file, temp_file)
```

This copies data from the uploaded file's file-like object into the temporary file.

### C. os – clean up the temporary file

The project removes the temporary file in a `finally` block:

```python
if temp_file_path and os.path.exists(temp_file_path):
    os.unlink(temp_file_path)
```

This is important because the temporary file should be removed after the remote upload completes, including when an exception occurs.

### D. uuid – generate unique database IDs

The database model uses:

```python
id = Column(
    UUID(as_uuid=True),
    primary_key=True,
    default=uuid.uuid4
)
```

`uuid.uuid4()` generates a random UUID for a new post. UUIDs are identifiers; they do not replace authentication or authorization.

## 5. Server-side upload workflow

The project performs the upload through the backend:

1. Streamlit sends the file and caption to FastAPI.
2. FastAPI validates the request parameter types and requires the authenticated user.
3. The backend copies the file to a temporary location.
4. The backend uses the ImageKit SDK to upload the file.
5. On successful remote upload, it creates a database `Post` containing the owner ID, caption, remote URL, media type and filename.
6. It commits the database record and returns the created post.
7. The `finally` block removes the temporary file and closes the incoming file object.

![File upload and external storage workflow](../assets/08-file-uploads-and-external-storage/01-file-upload-pipeline.svg)

## 6. ImageKit integration

The project initialises the ImageKit SDK in `app/images.py`:

```python
from dotenv import load_dotenv
from imagekitio import ImageKit
import os

load_dotenv()

imagekit = ImageKit(
    private_key=os.getenv("IMAGEKIT_PRIVATE_KEY"),
    public_key=os.getenv("IMAGEKIT_PUBLIC_KEY"),
    url_endpoint=os.getenv("IMAGEKIT_URL"),
)
```

The upload endpoint calls:

```python
upload_result = imagekit.upload_file(
    file=open(temp_file_path, "rb"),
    file_name=file.filename,
    options=UploadFileRequestOptions(
        use_unique_file_name=True,
        tags=["backend-upload"]
    )
)
```

The SDK uploads the file to ImageKit. The database stores the returned media URL and filename.

The project therefore separates two kinds of storage:

| Storage | What it stores |
|---|---|
| ImageKit | Actual image/video file |
| SQLite database | User ID, caption, URL, file type, filename and timestamp |

This is a common architecture: large media is stored in object/media storage while the relational database stores its metadata and ownership information.

## 7. Why server-side upload?

In this design, the FastAPI backend holds the ImageKit private key. The frontend does not need direct access to that private credential.

The server can also enforce:

- User authentication.
- File-type allow-lists.
- Upload size limits.
- Ownership and application-specific rules.
- Audit logging.

However, a backend upload is not automatically secure. The backend must validate the file and protect its storage credentials. Direct-to-cloud uploads can also be secure when the server issues restricted, short-lived upload authorization.

## 8. File upload security checklist

The tutorial is a learning example. Before accepting public uploads in a real application, add:

- A maximum upload size.
- An explicit allow-list of permitted extensions.
- Content validation; do not trust only the client-supplied MIME type.
- Safe filenames; do not use a client filename as a filesystem path.
- Authentication and authorization.
- Malware scanning when appropriate for the use case.
- Rate limits and quotas.
- Cleanup of temporary files after success and failure.
- A policy for deleting the remote media when the database record is deleted.

The project's current code uses `file.content_type.startswith("video/")` to choose a media type. That header is supplied by the client and should not be treated as proof of the file's actual contents.

## 9. Code-review observations from the source repository

- The endpoint does not show a strict file size or file-content validation step.
- If the ImageKit upload does not return the expected success status, the function has no explicit failure response in the shown code path.
- The ImageKit SDK call is written as a normal synchronous call inside an `async def` endpoint. If the SDK operation blocks, it can block the event loop; verify whether the SDK offers async support or move blocking work to an appropriate thread-pool strategy.
- The uploaded filename extension is used as the temporary file suffix. Treat this as untrusted input and validate it before relying on it.
- The temporary-file cleanup in `finally` is a useful pattern. Keep cleanup reliable even when upload or database operations fail.
- The media URL is stored in the database. Deleting a database row does not necessarily delete the remote object from ImageKit; remote deletion needs its own operation and failure-handling policy.

## 10. Quick revision

- File uploads commonly use `multipart/form-data`, not a normal JSON request body.
- `UploadFile` provides a file-like interface and upload metadata.
- `File()` declares file input; `Form()` declares form-field input.
- `shutil.copyfileobj()` copies file data between file-like objects.
- `tempfile` creates a temporary file; `os.unlink()` removes it.
- UUIDs generate unique resource identifiers.
- Server-side upload keeps private storage credentials on the backend.
- A database can store metadata while a media service stores the actual file.
- File validation, size limits, permissions and cleanup are required for safer production uploads.

## References

- [Tech With Tim - FastAPI Photo/Video Sharing repository](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
- [FastAPI - Request Files](https://fastapi.tiangolo.com/tutorial/request-files/)
- [FastAPI - Request Forms and Files](https://fastapi.tiangolo.com/tutorial/request-forms-and-files/)
- [Python - tempfile](https://docs.python.org/3/library/tempfile.html)
- [Python - shutil](https://docs.python.org/3/library/shutil.html)
- [ImageKit - Python SDK](https://github.com/imagekit-developer/imagekit-python)

---

**Previous →** [Database Integration with SQLAlchemy ORM](../07-database-integration-with-sqlalchemy-orm/README.md) | **Next →** [Authentication and Authorization](../09-authentication-and-authorization/README.md)
