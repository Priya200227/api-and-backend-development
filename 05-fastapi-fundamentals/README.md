# FastAPI Fundamentals and Backend Development

[← Back to API and Backend Development Repo](https://github.com/Priya200227/api-and-backend-development)

A structured learning path covering FastAPI fundamentals, modular API architecture, database integration, file uploads, authentication, and application lifecycle concepts.

## Learning Path

### Part 1 - FastAPI Fundamentals (CampusX)

| No. | Chapter | Main concepts |
|---:|---|---|
| 01 | [FastAPI Introduction and Setup](./01-fastapi-intro-and-setup/README.md) | FastAPI, Starlette, ASGI, Uvicorn, first endpoints, Swagger UI and ReDoc |
| 02 | [HTTP Methods in FastAPI](./02-http-methods-in-fastapi/README.md) | GET, POST, PUT, DELETE and CRUD mapping |
| 03 | [Path and Query Parameters](./03-path-and-query-parameters/README.md) | Dynamic path values, query strings, Path(), Query() and validation |
| 04 | [POST Request and Request Body](./04-post-request-and-request-body/README.md) | JSON request bodies, Pydantic models, computed fields and creation |
| 05 | [PUT and DELETE in FastAPI](./05-put-and-delete-in-fastapi/README.md) | Optional update schemas, exclude_unset, recomputing fields and deletion |

### Part 2 - Application Architecture

| No. | Chapter | Main concepts |
|---:|---|---|
| 06 | [Project Architecture and Routing](./06-fastapi-project-architecture-and-routing/README.md) | APIRouter, modular project structure, route prefixes, schemas, response models, UUIDs and API versioning |
| 07 | [Database Integration with SQLAlchemy ORM](./07-database-integration-with-sqlalchemy-orm/README.md) | ORM vs raw SQL, DeclarativeBase, engines, AsyncSession, dependencies, transactions and relationships |
| 08 | [File Uploads and External Storage](./08-file-uploads-and-external-storage/README.md) | UploadFile, File(), Form(), multipart, shutil, tempfile, ImageKit and upload safety |
| 09 | [Authentication and Authorization](./09-authentication-and-authorization/README.md) | Bearer tokens, JWT, FastAPI Users, protected routes and resource ownership |
| 10 | [Middleware, CORS and Application Lifespan](./10-middleware-cors-and-lifespan/README.md) | Timing middleware, CORS, startup/shutdown, sync vs async and resource lifecycle |

## Visual References (SVG)

- [Modular FastAPI architecture](./assets/06-fastapi-project-architecture/01-modular-fastapi-architecture.svg)
- [SQLAlchemy ORM and async session lifecycle](./assets/07-database-integration-with-sqlalchemy-orm/01-orm-session-lifecycle.svg)
- [File upload and external storage pipeline](./assets/08-file-uploads-and-external-storage/01-file-upload-pipeline.svg)
- [JWT authentication and resource ownership](./assets/09-authentication-and-authorization/01-jwt-auth-and-ownership.svg)
- [Middleware and application lifespan](./assets/10-middleware-cors-and-lifespan/01-middleware-and-lifespan.svg)

## Sources Used

- [CampusX - FastAPI playlist](https://www.youtube.com/@CampusX)
- [Brad Traversy - FastAPI Issue Tracker](https://github.com/bradtraversy/fastapi-issue-tracker)
- [NeuralNine - FastAPI Full Crash Course](https://www.youtube.com/@NeuralNine)
- [Dave Ebbelaar - FastAPI for AI Applications](https://github.com/daveebbelaar/fastapi-tutorial)
- [Tech With Tim - FastAPI Photo/Video Sharing](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
- [FastAPI Official Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy 2.0 Documentation](https://docs.sqlalchemy.org/en/20/)

## Recommended Practical Outcome

Extend the Patient Management API from the CampusX chapters into a modular application:

- Replace JSON file storage with MySQL and SQLAlchemy.
- Split endpoints into routers.
- Separate database models from Pydantic request/response schemas.
- Add authentication and resource-level authorization.
- Add automated tests.
- Keep credentials outside the source code.

This is the practical integration project for the concepts documented here.

---

[← Back to api-and-backend-development](https://github.com/Priya200227/api-and-backend-development)
