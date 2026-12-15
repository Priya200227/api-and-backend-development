# Database Integration with SQLAlchemy ORM

> [!NOTE]
> 
> **Source:** Tech With Tim - [TechwithTim FastAPI Photo/Video Sharing project Repo](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
>
> **Purpose:** Understand how a FastAPI backend works with a relational database using SQLAlchemy ORM, how Python classes map to database tables, how asynchronous sessions are managed through dependencies, and how foreign keys and relationships connect users with posts.

[← Back to FastAPI Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/05-fastapi-fundamentals)

## 1. Why use an ORM when SQL already exists?

An ORM (Object Relational Mapper) provides an object-oriented way to work with relational data.

You can build an entire FastAPI backend using raw SQL. ORM is not mandatory, and it does not eliminate SQL from the system. It maps selected Python classes and objects to database tables and rows, and generates SQL for many common operations.

### Raw SQL approach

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

### SQLAlchemy ORM approach

```python
post = Post(
    user_id=user.id,
    caption="My first post",
    url="https://example.com/image.jpg",
    file_type="image",
    file_name="image.jpg"
)

session.add(post)
await session.commit()
```

Both approaches ultimately execute database operations. With ORM, SQLAlchemy constructs SQL based on the mapped model and session operations.

### ORM benefits and trade-offs

| Benefits | Trade-offs |
|---|---|
| Less repetitive SQL for common CRUD | Generated SQL still needs to be understood |
| Python object model and relationships | Complex queries can be less readable |
| Session tracks object changes | Poor loading choices can cause N+1 queries |
| Can work across several relational databases | Dialect-specific features still differ |
| Integrates naturally with typed Python models | Adds an abstraction and learning curve |

**Practical rule:** use ORM for common application CRUD and relationship handling. Keep SQL skills for analytical queries, window functions, complex joins and performance investigation. Benchmark important queries rather than assuming ORM is always faster or slower.

![ORM mapping and database session lifecycle](../assets/07-database-integration-with-sqlalchemy-orm/01-orm-session-lifecycle.svg)

## 2. ORM models and Pydantic schemas are different

This distinction is essential.

| Type | Responsibility |
|---|---|
| SQLAlchemy ORM model | Describes database tables, columns, keys and relationships. |
| Pydantic schema | Describes validated request and response data exchanged through the API. |

A SQLAlchemy model maps to database structure. A Pydantic model describes an API contract. They can represent similar information, but they are not interchangeable.

## 3. DeclarativeBase and table models

The Tech With Tim project defines:

```python
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
```

`Base` is the common declarative base for the application's ORM models.

The project then declares a post model:

```python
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

The class describes the `posts` table and its columns.

The source uses SQLAlchemy's `Column` declarative style. SQLAlchemy 2.x also supports a typed style using `Mapped` and `mapped_column()`; both are mapping approaches, but use the syntax consistently within a project.

## 4. Engine, database URL and driver

The source project uses:

```python
DATABASE_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(DATABASE_URL)
```

Breakdown:

- `sqlite` identifies the database dialect.
- `aiosqlite` is the asynchronous SQLite driver.
- `./test.db` is a local database file path.
- `create_async_engine()` creates the SQLAlchemy async engine.

An engine is the long-lived database connectivity component. It manages connections and the pool. It is not the same thing as a per-request session.

The example uses SQLite for convenience. The concepts carry over to MySQL, but the database URL, async driver and some type definitions must match the selected database.

## 5. AsyncSession and async_sessionmaker

The project creates a session factory:

```python
async_session_maker = async_sessionmaker(
    engine,
    expire_on_commit=False
)
```

- `async_sessionmaker` is a factory that creates new `AsyncSession` objects.
- `AsyncSession` represents a unit of work with the database.
- `expire_on_commit=False` allows loaded object attributes to remain accessible after commit without automatically expiring them.

A session is not a permanent database connection to be shared by every request. The usual pattern is to create a session for a request or unit of work, use it, then close it.

> [!IMPORTANT]
> A single `AsyncSession` is stateful and should not be shared across concurrent asyncio tasks. Use a separate session for each concurrent task.

## 6. Dependency Injection for database sessions

The Tech With Tim project defines:

```python
async def get_async_session():
    async with async_session_maker() as session:
        yield session
```

The endpoint requests a session through FastAPI:

```python
@app.post("/upload")
async def upload_file(
    session: AsyncSession = Depends(get_async_session)
):
    ...
```

FastAPI calls the dependency and provides the yielded session to the endpoint.

The async context manager closes the session when the dependency lifecycle is complete. The endpoint is responsible for committing or rolling back its transaction.

### Why use `yield`?

A dependency using `yield` can provide a resource before the endpoint executes and perform cleanup afterwards. A database session is a common example.

## 7. Create, commit, refresh and delete

The upload endpoint creates a `Post` object and stores it:

```python
session.add(post)
await session.commit()
await session.refresh(post)
```

- `session.add(post)` adds the object to the session's unit of work.
- `commit()` flushes pending changes and commits the database transaction.
- `refresh(post)` reloads the object from the database, which is useful when database-generated values need to be retrieved.

The delete endpoint uses:

```python
await session.delete(post)
await session.commit()
```

Calling `delete()` marks the ORM object for deletion; the commit persists that change.

### Transactions

A transaction groups database operations into a unit of work. A commit makes the transaction's changes permanent. A rollback cancels uncommitted changes.

Do not confuse closing a session with committing a transaction. Closing/cleanup is resource management; commit and rollback are transaction decisions.

## 8. Reading data with select()

The project retrieves posts using SQLAlchemy's 2.x `select()` construct:

```python
result = await session.execute(
    select(Post).order_by(Post.created_at.desc())
)

posts = result.scalars().all()
```

- `select(Post)` describes the query.
- `order_by(Post.created_at.desc())` sorts newest posts first.
- `execute()` sends the statement through the session.
- `scalars()` extracts the ORM entities from the result.
- `all()` collects the results.

The same idea can filter by user:

```python
result = await session.execute(
    select(Post).where(Post.user_id == user.id)
)

posts = result.scalars().all()
```

## 9. ForeignKey and one-to-many relationships

The project models the relationship between users and posts.

In `User`:

```python
class User(SQLAlchemyUserTableUUID, Base):
    posts = relationship("Post", back_populates="user")
```

In `Post`:

```python
user_id = Column(
    UUID(as_uuid=True),
    ForeignKey("user.id"),
    nullable=False
)

user = relationship("User", back_populates="posts")
```

This represents a one-to-many relationship:

- One user can own many posts.
- Each post belongs to one user.

The pieces have different responsibilities:

| Construct | Role |
|---|---|
| `ForeignKey("user.id")` | Defines the database-level reference to the user table's primary key. |
| `relationship()` | Provides ORM-level object navigation between related entities. |
| `back_populates` | Connects the relationship attributes on both ORM models. |

This is similar to customers and orders, users and uploads, or projects and tasks.

## 10. Lifespan and table creation

The project creates database tables during application startup:

```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)
```

The code before `yield` runs during startup. The application then serves requests. Code after `yield` can perform shutdown cleanup; this tutorial's sample does not add a cleanup block.

Its table creation function uses:

```python
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

`create_all()` is convenient for a small tutorial. For an evolving production schema, use database migrations such as Alembic rather than relying on `create_all()` to change existing tables.

## 11. Project-specific code-review notes

- The sample uses `UUID` imported from the PostgreSQL dialect while its configured URL uses SQLite. A dialect-specific type can reduce portability. Check the actual database dialect and consider SQLAlchemy's generic `Uuid` type when cross-database support is needed.
- The source's `PostCreate` and `PostResponse` Pydantic schemas are defined, but the displayed upload and feed routes do not consistently use them as response models.
- The feed query can use `result.scalars().all()` to express ORM entity extraction more directly than iterating through `result.all()`.
- Database sessions should be request-scoped or unit-of-work scoped, not shared between concurrent tasks.
- File upload and ImageKit operations are covered in the next chapter; the database stores media metadata and the remote URL, not the media binary itself.

## 12. What changes when using MySQL?

The Tech With Tim project uses SQLite, but your own backend learning can use MySQL.

The architecture stays conceptually similar:

1. Install a MySQL-compatible driver.
2. Configure the SQLAlchemy database URL for that driver.
3. Create an engine for the selected sync or async driver.
4. Create a session factory.
5. Define mapped models and relationships.
6. Inject a session into FastAPI endpoints.
7. Use transactions for writes.

Do not assume every SQLite type or SQL expression works identically on MySQL. Test database-specific behaviour.

## 13. Quick revision

- ORM maps selected Python classes to relational tables and object instances to row data.
- ORM does not remove SQL; it generates SQL for common operations.
- `DeclarativeBase` provides the base for declarative ORM models.
- Engine manages connectivity; a session represents a unit of work.
- `async_sessionmaker` creates `AsyncSession` objects.
- `Depends(get_async_session)` injects a session into an endpoint.
- `yield` dependencies can handle resource cleanup.
- `commit()` commits a transaction; `refresh()` reloads object data.
- `ForeignKey` establishes the database reference; `relationship()` provides ORM navigation.
- Use raw SQL when it is clearer or more appropriate, and inspect generated SQL when performance matters.

## References

- [Tech With Tim - FastAPI Photo/Video Sharing repository](https://github.com/techwithtim/FastAPIPhotoVideoSharing)
- [SQLAlchemy 2.0 - ORM Quick Start](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
- [SQLAlchemy 2.0 - AsyncIO](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [FastAPI - Dependencies with yield](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/)
- [FastAPI - SQL Databases](https://fastapi.tiangolo.com/tutorial/sql-databases/)

---

**Previous →** [FastAPI Project Architecture and Routing](../06-fastapi-project-architecture-and-routing/README.md) | **Next →** [File Uploads and External Storage](../08-file-uploads-and-external-storage/README.md)
