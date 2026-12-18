# Database Integration with SQLAlchemy ORM

> [!NOTE]
>
> **Source:** Tech With Tim - [FastAPI Photo/Video Sharing project](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
> 
> **Purpose:** Understand how FastAPI uses SQLAlchemy ORM to work with a relational database, manage asynchronous sessions, perform CRUD operations, and model relationships between tables.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/04-fastapi-fundamentals)

## 1. Why use an ORM when SQL already exists?

An **Object-Relational Mapper (ORM)** lets application code work with relational data through Python objects 

> [!NOTE]
> ORM lets you interact with databases using Python objects instead of SQL - easier and less error-prone. You define Python classes (models), and SQLAlchemy converts them into SQL. It makes your FastAPI code cleaner and more Pythonic.

SQLAlchemy maps Python classes to database tables and Python objects to table rows, and can generate SQL for common operations.

ORM is optional: a FastAPI application can use raw SQL directly. SQLAlchemy does not eliminate SQL; understanding SQL is still important for complex queries and performance troubleshooting.

**Raw SQL**

```python
cursor.execute(
    """
    INSERT INTO posts (user_id, caption, file_type)
    VALUES (%s, %s, %s)
    """,
    (101, "My first post", "image")
)
connection.commit()
```

**SQLAlchemy ORM**

```python
post = Post(
    user_id=user.id,
    caption="My first post",
    url="https://example.com/image.jpg",
    file_type="image",
    file_name="image.jpg",
)

session.add(post)
await session.commit()
```

Both approaches ultimately execute SQL against the database. With ORM, SQLAlchemy builds the statement from the mapped model and session operations.

### Why use a database with FastAPI?
A database lets the API persist data - so the data stays even after your app restarts. With a database, we can save users, store application data, run queries and filters, and build real-world applications.
FastAPI doesn't force you to use any one particular database, but SQLAlchemy is one of the most common and flexible choices.


## 2. ORM models vs Pydantic schemas

These have different responsibilities:

| Type | Responsibility |
|---|---|
| **SQLAlchemy ORM model** | Defines database tables, columns, primary keys, foreign keys and relationships. |
| **Pydantic schema** | Defines and validates the data an API accepts or returns. |

They may describe similar fields, but they are not interchangeable. An ORM model represents the database structure; a Pydantic schema represents the API contract.

## 3. DeclarativeBase and ORM models

SQLAlchemy uses a declarative base class to register ORM models.

```python
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
```

A model class maps to a database table. For example, the project defines a `Post` model:

```python
from sqlalchemy import Column
from database import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"), nullable=False)
    caption = Column(Text)
    url = Column(String, nullable=False)
    file_type = Column(String, nullable=False)
    file_name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
```

Here, `Post` represents the `posts` table, and its mapped attributes represent table columns. The `user_id` field references the related user's primary key.

> [!NOTE]
>
> This source project uses SQLAlchemy's `Column` style. SQLAlchemy 2.x also supports typed mappings with `Mapped` and `mapped_column()`. Choose a style and use it consistently in a project.

## 4. Database URL and engine

The source project uses SQLite with an asynchronous driver:

```python
DATABASE_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(DATABASE_URL)
```

The URL contains three important parts:

| Part | Meaning |
|---|---|
| `sqlite` | Database dialect. |
| `aiosqlite` | Asynchronous database driver. |
| `./test.db` | Location of the SQLite database file. |

The **AsyncEngine** manages database connectivity and connections, commonly using a connection pool. It is usually created once and reused by the application. It is not the same as an individual database session.

## 5. Async sessions and FastAPI dependency injection

The application creates a session factory using the engine:

```python
from database import engine

async_session_maker = async_sessionmaker(
    engine,
    expire_on_commit=False,
)
```

- `async_sessionmaker` is a factory that creates new `AsyncSession` objects.
- `AsyncSession` is the unit of work used to interact with the database.
- `expire_on_commit=False` keeps loaded object attributes available after a commit instead of expiring them automatically.

A common FastAPI dependency provides one session to an endpoint:

```python
async def get_async_session():
    async with async_session_maker() as session:
        yield session
```

An endpoint requests that session with `Depends()`:

```python
@app.post("/upload")
async def upload_file(
    session: AsyncSession = Depends(get_async_session),
):
    ...
```

FastAPI resolves the dependency before calling the endpoint. The yielded session is available to the endpoint, and the `async with` context closes it when the dependency lifecycle finishes. The endpoint or service layer remains responsible for committing or rolling back the transaction.

![SQLAlchemy ORM and Async Session Flow](../assets/07-database-integration-with-sqlalchemy-orm/07-orm-async-session-flow.svg)

**Detailed explanation of the image:** [ORM and Async Session Flow](./orm-async-session-flow.md)

**Synchronous SQLAlchemy notes (Telusko / Sheryians):** [SQLAlchemy Synchronous Session Guide](./sqlalchemy-synchronous-session-guide.md)

> [!IMPORTANT]
>
> Do not share one `AsyncSession` between concurrent asyncio tasks. Create a separate session for each request or unit of work.

## 6. CRUD operations and transactions

The session tracks ORM objects and coordinates database operations.

**Create a record**

```python
session.add(post)
await session.commit()
await session.refresh(post)
```

| Operation | Purpose |
|---|---|
| `session.add(post)` | Adds the object to the session's unit of work. It does not commit the record. |
| `await session.commit()` | Commits the current database transaction. |
| `await session.refresh(post)` | Reloads the object from the database, for example to retrieve generated values. |

**Delete a record**

```python
await session.delete(post)
await session.commit()
```

`delete()` marks the object for deletion in the session. The commit persists that change.

**Transactions:** A transaction groups database operations into a unit of work. `commit()` makes its changes permanent; `rollback()` cancels uncommitted changes when an operation needs to be aborted.

```python
try:
    session.add(post)
    await session.commit()
    await session.refresh(post)
except Exception:
    await session.rollback()
    raise
```

Closing a session and committing a transaction are different actions. Session cleanup releases resources; it does not replace an explicit commit.

## 7. Reading data with `select()`

SQLAlchemy 2.x uses the `select()` construct to describe queries.

```python
result = await session.execute(
    select(Post).order_by(Post.created_at.desc())
)

posts = result.scalars().all()
```

- `select(Post)` builds a query for `Post` objects.
- `order_by(Post.created_at.desc())` sorts by newest first.
- `execute()` runs the statement through the session.
- `scalars().all()` extracts and collects the ORM objects.

To filter posts for one user:

```python
result = await session.execute(
    select(Post).where(Post.user_id == user.id)
)

posts = result.scalars().all()
```

## 8. Foreign keys and relationships

The project models a **one-to-many relationship** between users and posts: one user can have many posts, while each post belongs to one user.

In the `Post` model:

```python
user_id = Column(
    UUID(as_uuid=True),
    ForeignKey("user.id"),
    nullable=False,
)

user = relationship("User", back_populates="posts")
```

In the `User` model:

```python
posts = relationship("Post", back_populates="user")
```

| Construct | Responsibility |
|---|---|
| `ForeignKey("user.id")` | Defines the database-level reference to the user's primary key. |
| `relationship()` | Provides ORM-level navigation between related objects. |
| `back_populates` | Connects the relationship attributes on both ORM models. |

The same pattern applies to relationships such as customers and orders or projects and tasks.

## 9. Application lifespan and table creation

The source project uses FastAPI's lifespan context to run database setup during application startup:

```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)
```

The code before `yield` runs at startup. The application then handles requests. Code after `yield` can be used for shutdown cleanup.

The table creation function uses the engine:

```python
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

`create_all()` is convenient for a small tutorial. For an evolving production database schema, use migrations (for example, Alembic) to manage schema changes.

## 10. What changes when using MySQL?

The source project uses SQLite, but the overall SQLAlchemy pattern is similar when connecting to MySQL:

1. Install a MySQL-compatible driver.
2. Set the database URL for the selected driver.
3. Create the appropriate synchronous or asynchronous engine.
4. Create a session factory.
5. Define ORM models and relationships.
6. Provide sessions to FastAPI endpoints through dependencies.
7. Manage write operations with transactions.

The database URL, driver, and some data types must match the database dialect. Do not assume SQLite-specific behaviour will work identically on MySQL.

## Key takeaways

- ORM maps Python classes and objects to relational tables and rows; it does not remove the need to understand SQL.
- ORM models describe database structure; Pydantic schemas describe API input and output.
- The engine manages connectivity; `async_sessionmaker` creates sessions; `AsyncSession` manages database work and transactions.
- FastAPI dependencies can provide a session with `Depends()` and clean it up with a `yield` dependency.
- Use `commit()` and `rollback()` to manage transactions; closing a session is resource cleanup.
- `ForeignKey` defines a database reference, while `relationship()` provides ORM-level navigation.

## References

- [Tech With Tim - FastAPI Photo/Video Sharing repository](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
- [SQLAlchemy 2.0 - ORM Quick Start](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
- [SQLAlchemy 2.0 - AsyncIO](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [FastAPI - Dependencies with `yield`](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/)
- [FastAPI - SQL Databases](https://fastapi.tiangolo.com/tutorial/sql-databases/)

---

**Previous →** [FastAPI Project Architecture and Routing](../06-fastapi-project-architecture-and-routing/README.md) | **Next →** [File Uploads and External Storage](../08-file-uploads-and-external-storage/README.md)
