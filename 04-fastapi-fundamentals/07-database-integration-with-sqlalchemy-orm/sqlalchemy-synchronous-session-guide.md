# Synchronous SQLAlchemy ORM and Session Flow in FastAPI

> [!NOTE]
> 
> **Sources:** [FastAPI for Beginners - Telusko](https://www.youtube.com/@Telusko) , [FastAPI Full Course - Sheryians AI School](https://www.youtube.com/@SheryiansAI)
> 
> **Purpose:** Understand how a synchronous FastAPI application connects to PostgreSQL or MySQL using SQLAlchemy, how the Engine and Session factory work, how a database Session is provided to each request, and how ORM objects are committed to the database.

[← Back to FastAPI Fundamentals](https://github.com/Priya200227/api-and-backend-development/tree/main/04-fastapi-fundamentals)

> [!IMPORTANT]
> 
> Your main Chapter 07 notes cover the **asynchronous** SQLAlchemy workflow (`AsyncEngine`, `async_sessionmaker`, `AsyncSession`). This companion file covers the **synchronous** workflow shown in Telusko and Sheryians (`create_engine`, `sessionmaker`, `Session`). The concepts are similar, but the APIs and drivers differ. Do not mix synchronous and asynchronous session code in the same flow.

## 1. The complete request-to-database flow

A client does not connect directly to PostgreSQL or MySQL. It sends an HTTP request to FastAPI. FastAPI validates the incoming data, the endpoint uses a SQLAlchemy Session, and SQLAlchemy communicates with the database through the Engine and its connection pool.

```mermaid
flowchart LR
    A[Client<br/>Sends JSON] --> B[FastAPI endpoint]
    B --> C[Pydantic schema<br/>Validates input]
    C --> D[Session dependency<br/>Provides a Session]
    D --> E[SQLAlchemy Session<br/>ORM objects and transaction]
    E --> F[Engine and connection pool]
    F --> G[(PostgreSQL / MySQL)]
    G --> F --> E --> B --> A
```

**Read the flow this way:**

1. The client sends JSON in an HTTP request.
2. FastAPI uses a Pydantic model to validate the request body.
3. FastAPI resolves `Depends(get_db)` and provides a database Session to the endpoint.
4. The endpoint works with SQLAlchemy ORM objects and queries.
5. The Session uses the Engine to obtain a database connection and execute SQL.
6. A successful write is committed; the dependency closes the Session after the request finishes.
7. FastAPI returns the response to the client.

The Session is not itself the database or a permanent connection. It is the unit-of-work object that tracks ORM changes and coordinates a transaction. The Engine manages database connectivity and the connection pool.

## 2. Configure the database URL

A database URL tells SQLAlchemy which database dialect and Python driver to use, as well as where the database is located.

### PostgreSQL example

```text
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@HOST:5432/DATABASE_NAME
```

### MySQL example

```text
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@HOST:3306/DATABASE_NAME
```

| URL component | Meaning |
|---|---|
| `postgresql` / `mysql` | Database dialect |
| `psycopg` / `pymysql` | Python database driver |
| `USERNAME` | Database account |
| `PASSWORD` | Database account password |
| `HOST` | Database server address, such as `localhost` |
| `5432` / `3306` | Common default PostgreSQL / MySQL ports |
| `DATABASE_NAME` | Existing database to connect to |

The driver must be installed separately. For example:

```bash
pip install sqlalchemy psycopg
```

For MySQL with PyMySQL:

```bash
pip install sqlalchemy pymysql
```

> [!WARNING]
> These URLs are examples only. Do not commit real usernames, passwords or database URLs to GitHub. Put secrets in environment variables or a local `.env` file that is excluded by `.gitignore`. If a password contains special characters such as `@`, `/` or `:`, build the URL with SQLAlchemy's `URL.create()` instead of manually concatenating the string.

## 3. Create the SQLAlchemy Engine

```python
from sqlalchemy import create_engine

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)
```

**What does the Engine do?**

- It knows which database dialect and driver SQLAlchemy should use.
- It manages the pool of database connections.
- It provides connections to Sessions when database work is needed.
- It is normally created once when the application is configured and reused; do not create a new Engine for every request.

### Important: `create_engine()` does not immediately prove that the database is reachable

SQLAlchemy Engine connections are lazy. `create_engine()` creates the Engine and its pool configuration, but the first actual DBAPI connection is normally made when the Engine is asked to connect or execute a statement.

You can test connectivity explicitly:

```python
from sqlalchemy import text

with engine.connect() as connection:
    result = connection.execute(text("SELECT 1")).scalar_one()
    print("Database connection successful:", result)
```

`SELECT 1` is a simple connectivity check supported by PostgreSQL and MySQL. A version query is dialect-specific: PostgreSQL uses `SELECT version()`, while MySQL uses `SELECT VERSION()`.

## 4. Create the ORM Base and database models

SQLAlchemy needs a declarative base so it can keep track of the ORM models and their table metadata.

### Recommended SQLAlchemy 2.x style

```python
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
```

Every ORM model inherits from `Base`:

```python
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class StudentDB(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_code: Mapped[str] = mapped_column(String(20), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(100))
    age: Mapped[int]
    course: Mapped[str] = mapped_column(String(80))
    marks: Mapped[int]
    email: Mapped[str] = mapped_column(String(255), unique=True)
```

- `StudentDB` is a Python class mapped to the `students` table.
- `__tablename__` specifies the database table name.
- `mapped_column()` defines a table column and its properties.
- `primary_key=True` identifies the primary key.
- `unique=True` adds a uniqueness constraint.
- `index=True` asks SQLAlchemy to define an index for the column.

### Older style used in many tutorials

You may also see:

```python
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
```

This is the older declarative-base pattern. It is still encountered in existing code and tutorials, but for new SQLAlchemy 2.x code, prefer the `DeclarativeBase` class shown above. Do not define two separate Bases in one model set; all related models should share the same Base/metadata registry.

### Pydantic BaseModel is not SQLAlchemy Base

These names are easy to confuse, but they solve different problems:

| Class | Responsibility |
|---|---|
| `BaseModel` from Pydantic | Validates and serializes data entering or leaving the API |
| `Base` from SQLAlchemy | Registers ORM models and their database table metadata |
| `StudentCreate` | Example API request schema |
| `StudentDB` | Example SQLAlchemy model mapped to a database table |

## 5. Create a Session factory with `sessionmaker`

```python
from sqlalchemy.orm import sessionmaker

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
)
```

`sessionmaker` is a **factory**. Calling it creates a new Session:

```python
db = SessionLocal()
```

| Component | Responsibility |
|---|---|
| `engine` | Manages database connectivity and the connection pool |
| `SessionLocal` | Factory configured to create Sessions bound to the Engine |
| `db` | One Session instance used for a unit of database work |

### What does `bind=engine` mean?

It associates the Session factory with the Engine. Sessions created by `SessionLocal()` know which Engine to use when they need a database connection.

### What does `autoflush=False` mean?

Autoflush controls whether pending ORM changes are flushed automatically before certain ORM queries. It is a configuration choice, not a requirement. Even when autoflush is disabled, `commit()` flushes pending changes before committing the transaction.

You may see this older tutorial form:

```python
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)
```

`autocommit=False` is already the normal SQLAlchemy Session behaviour and does not need to be specified in current SQLAlchemy 2.x code. A Session transaction is explicitly completed with `commit()` or cancelled with `rollback()`.

## 6. Provide one Session per request using FastAPI `Depends()` and `yield`

A database Session should have a clear lifecycle. A common FastAPI dependency creates one Session for the request, yields it to the endpoint, and closes it during cleanup.

```python
from collections.abc import Generator
from sqlalchemy.orm import Session

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
```

Use it in a route:

```python
from typing import Annotated
from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

app = FastAPI()

DbSession = Annotated[Session, Depends(get_db)]

@app.get("/students")
def get_students(db: DbSession):
    ...
```

### What happens around `yield`?

1. FastAPI calls `get_db()` before the endpoint runs.
2. `SessionLocal()` creates a Session.
3. `yield db` provides that Session to the endpoint.
4. The endpoint performs database work.
5. When the request finishes, the dependency resumes and `finally` closes the Session.
6. If an exception is raised while the dependency is active, the `except` block rolls back the current transaction and re-raises the exception.

> [!IMPORTANT]
> A Session is scoped to a request or a unit of work, not shared globally across all requests. Multiple requests can have separate Sessions at the same time. Closing a Session does not mean that the whole application or Engine is shut down; it releases the Session's resources back to the connection pool.

## 7. Add a record: `add()` is not the same as `commit()`

```python
student = StudentDB(
    student_code="S001",
    name="Aarav Sharma",
    age=25,
    course="Python",
    marks=80,
    email="aarav@example.com",
)

db.add(student)
db.commit()
db.refresh(student)
```

| Operation | Meaning |
|---|---|
| `db.add(student)` | Adds the object to the Session's unit of work. It is pending; this line alone does not make the transaction permanent. |
| `db.flush()` | Sends pending INSERT/UPDATE/DELETE statements to the database inside the current transaction, without committing it. |
| `db.commit()` | Flushes pending changes and commits the current transaction. |
| `db.refresh(student)` | Reloads the object from the database, useful for values generated or changed by the database. |
| `db.rollback()` | Rolls back the current uncommitted transaction. |
| `db.close()` | Closes the Session and releases its resources; it is not a substitute for commit. |

### A safer write pattern

```python
try:
    db.add(student)
    db.commit()
    db.refresh(student)
except Exception:
    db.rollback()
    raise
```

If a transaction fails, roll it back before trying to use the same Session again. Avoid swallowing the exception; re-raise it or translate it into an appropriate application error at the correct layer.

## 8. Read records from the database

Older tutorials often use the legacy query style:

```python
students = db.query(StudentDB).all()
```

This is still available, but SQLAlchemy 2.x recommends the `select()` style:

```python
from sqlalchemy import select

students = db.scalars(select(StudentDB)).all()
```

Filter by a value:

```python
student = db.scalar(
    select(StudentDB).where(StudentDB.student_code == "S001")
)
```

`db.scalar()` returns the first scalar result, or `None` when there is no match. `db.scalars(...).all()` returns all ORM objects from the result.

You can also read by primary key with `db.get(StudentDB, primary_key_value)`. `Session.get()` looks up the mapped primary key; use a `select(...).where(...)` expression for a different column such as `student_code`.

## 9. Convert Pydantic input into data for the ORM model

A common API flow uses a Pydantic request schema to validate client input, then converts the validated model into a dictionary using `model_dump()`.

```python
from pydantic import BaseModel, Field, field_validator

class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    age: int = Field(gt=0, lt=120)
    course: str
    marks: int = Field(ge=0, le=100)
    email: str

    @field_validator("name")
    @classmethod
    def name_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Name must not be blank")
        return value
```

- `Field()` declares field constraints and metadata.
- `@field_validator("name")` registers a validation function for the `name` field.
- `@classmethod` makes the validator receive the model class as `cls` and the field value as `value`.
- The validator should return the cleaned/validated value or raise a validation error.

Convert the validated Pydantic object to a Python dictionary:

```python
student_data = student_request.model_dump()
student = StudentDB(**student_data)
db.add(student)
```

`model_dump()` is a Pydantic v2 method, not a SQLAlchemy method. It returns the validated model's data as a dictionary. The ORM model still needs to define the corresponding database columns, and the values passed to it must match those columns.

For email syntax validation, Pydantic also provides `EmailStr`; install the optional `email-validator` dependency when using it.

## 10. Create database tables with `Base.metadata.create_all()`

```python
Base.metadata.create_all(bind=engine)
```

- `Base.metadata` contains the table definitions registered by the ORM models that inherit from `Base`.
- `create_all()` checks the registered tables and creates those that do not already exist.
- `bind=engine` tells SQLAlchemy which database Engine to use for the DDL statements.

**Important:**

- The database itself must already exist. `create_all()` creates tables, not the PostgreSQL/MySQL database.
- Import the model modules before calling `create_all()` so their table definitions have been registered in `Base.metadata`.
- `create_all()` does not migrate or alter existing table structures to match every future model change. Use Alembic migrations to manage evolving schemas.

## 11. Synchronous vs asynchronous SQLAlchemy

Your repository already documents the asynchronous version in [ORM and Async Session Flow](./orm-async-session-flow.md). This table connects the two approaches:

| Synchronous SQLAlchemy | Asynchronous SQLAlchemy |
|---|---|
| `create_engine()` | `create_async_engine()` |
| `sessionmaker()` | `async_sessionmaker()` |
| `Session` | `AsyncSession` |
| Synchronous DBAPI driver, e.g. `pymysql` or sync `psycopg` | Async driver, e.g. `asyncpg`, `asyncmy` or `aiomysql` |
| `db.execute(...)` | `await db.execute(...)` |
| `db.commit()` | `await db.commit()` |
| `db.close()` | `await db.close()` (or use `async with`) |

Neither approach is automatically the correct choice for every application. Use a synchronous driver with synchronous Session operations, or an asynchronous driver with AsyncSession and `await`. Do not call synchronous database operations as if they were awaitable.

## 12. Mental model: remember the responsibilities

| Component | Remember it as | Lifetime |
|---|---|---|
| Database URL | Where and how to connect | Configuration |
| Engine | Connectivity manager and connection pool | Usually application-wide |
| `Base` | Registry for ORM table metadata | Application-wide |
| `SessionLocal` | Session factory bound to the Engine | Usually application-wide |
| `Session` / `db` | One unit of database work | Request or unit of work |
| `get_db()` | Creates, yields and closes a Session | Runs for a request using it |
| `commit()` | Completes the transaction | When the application decides to persist writes |
| `rollback()` | Cancels uncommitted changes | When the transaction must be abandoned |

### Quick memory line

**Database URL → Engine → Session factory → Session → ORM operations → Commit / Rollback → Close**

## References

- [SQLAlchemy 2.0 - Engine Configuration](https://docs.sqlalchemy.org/en/20/core/engines.html)
- [SQLAlchemy 2.0 - Session Basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html)
- [SQLAlchemy 2.0 - ORM Quick Start](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
- [SQLAlchemy 2.0 - Transactions and Connection Management](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html)
- [FastAPI - Dependencies with `yield`](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/)
- [FastAPI - SQL Databases](https://fastapi.tiangolo.com/tutorial/sql-databases/)
- [Pydantic - Validators](https://docs.pydantic.dev/latest/concepts/validators/)
- [Pydantic - Serialization](https://docs.pydantic.dev/latest/concepts/serialization/)
- [Pydantic basics example](https://github.com/tanishq-latent/FastAPI/blob/main/pydantic_basics.py)
- [Telusko - FastAPI for Beginners](https://www.youtube.com/@Telusko)
- [Sheryians AI School - FastAPI Full Course](https://www.youtube.com/@SheryiansAI)

---

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/04-fastapi-fundamentals)
