# Resource Modeling and URI Design

> [!NOTE]
>
> **Section:** REST API Design Like a Senior Engineer - [By System Design Lab](https://youtu.be/BvtIqaiabJA?si=fWE1yQrZGV4gH2iT) (resource modeling and URI design sections); 9 Must-Know REST API Design Principles - [By ByteMonk](https://youtu.be/pJ83mmqcvoQ?si=gPtItpGSWgbWlPe2) (resource naming and hierarchical URIs).
> 
> **Purpose:** Learn how to turn an application's domain concepts, attributes and relationships into API resources and clear, stable URI paths. Design collection, item and nested resource paths, and decide when relationships or actions should be represented as resources.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

A useful API does not begin with a list of URLs or a copy of the database schema. It begins with the problem the application solves and the concepts that consumers need to work with.

**Resource modeling** is the process of identifying those concepts, understanding their attributes and relationships, and deciding which ones should be exposed as API resources. **URI design** then gives those resources consistent identifiers.

The central idea is:

> Model the things the application needs to expose. Give those things stable identities. Use URI paths to identify them and their relationships.

This chapter uses a photo-sharing application as a running example. The same approach applies to e-commerce, analytics, finance, inventory and other business domains.

## 1. What is resource modeling?

A **resource** is a conceptual item or concept that an API makes identifiable and available for interaction. Examples include a user, post, order, product, payment or collection of records.

Resource modeling asks:

- What concepts does the application need to expose?
- Which concepts need their own identity?
- Which values simply describe another concept?
- How are the concepts related?
- Which resources should be addressable independently?

A resource is an API-level abstraction. It is not automatically a database table, database row, Python class or screen in the user interface.

### Do not start by copying database tables

A database schema describes how data is stored. An API resource model describes the concepts and relationships that consumers need to work with. They influence each other, but they do not have to be identical.

For example, a database might split a user's profile across `users`, `user_settings,` and `user_photos` tables. The API may still expose one `users/{user_id}` resource, with a separate photo resource only when photos have an independent lifecycle or need their own access rules.

## 2. Start with the domain: entities, attributes and relationships

Before writing URI paths, inspect the application's use cases, screens, workflows and business language. List the important nouns, then classify them. A noun is only a candidate; it does not automatically deserve its own resource.

### Entity

An **entity** is a domain concept the system needs to distinguish as an individual thing. It commonly has an identifier and may have its own lifecycle. An entity is a candidate for an API resource, but the API does not have to expose every entity independently.

In a photo-sharing application:

- A user is an entity.
- A post is an entity.
- A comment is an entity.

### Attribute

An **attribute** describes an entity. It normally does not need an independent identity in the API.

Examples:

- `username`, `email` and `display_name` describe a user.
- `caption` and `created_at` describe a post.
- `body` describes a comment.

An attribute can become a resource when the domain gives it an independent identity, lifecycle, history or access-control boundary. For example, a current avatar may simply be a user attribute; an image library with separately managed photos may expose each image as a resource.

### Relationship

A **relationship** describes how entities are connected.

| Relationship | Example | Meaning |
|---|---|---|
| One-to-one | User ↔ Profile | One user has one profile in this model. |
| One-to-many | User → Posts | One user can author many posts; each post has one author. |
| Many-to-many | Users ↔ Posts through Likes | A user can like many posts, and a post can be liked by many users. |

A relationship does not always need its own resource. Consider whether the relationship has data or behaviour of its own. If a like records `created_at`, can be independently removed, or has its own permissions or lifecycle, modelling it as a resource can make sense. If it is only a simple association, exposing a separate full resource may add unnecessary complexity.

![Classifying domain concepts as entities, attributes and relationships](../assets/03-resource-modeling-and-uri-design/02-entities-attributes-and-relationships.png)

## 3. Build a resource model from the application

Use this repeatable workflow:

1. **Read the use cases:** What information does each screen or workflow need?
2. **List domain concepts:** Identify candidate nouns such as users, posts, comments, likes and followers.
3. **Separate entities from attributes:** Ask whether the application needs to identify and refer to this concept independently.
4. **Map relationships:** Identify one-to-one, one-to-many and many-to-many connections.
5. **Promote meaningful relationships:** If a relationship carries its own data or lifecycle, consider modelling it as a resource.
6. **Assign stable identifiers:** Choose identifiers that do not change when descriptive fields change.
7. **Design URI paths:** Define collection, item and nested paths for the resources consumers need to access.

![Resource modeling workflow from domain concepts to URI paths](../assets/03-resource-modeling-and-uri-design/01-resource-modeling-workflow.png)

### Example: a photo-sharing application

Imagine the application supports user profiles, posts, comments, likes and follows.

| Domain concept | Classification | Why |
|---|---|---|
| User | Entity/resource | Users need stable identities and can be referenced by other resources. |
| Post | Entity/resource | Each post has its own identity, author and lifecycle. |
| Comment | Entity/resource | Each comment can be addressed, edited or removed independently. |
| Caption | Attribute | It describes a post and normally has no independent identity. |
| Avatar | Usually an attribute | It may simply be the current image value on a user. It can become a resource if images are independently managed. |
| Like | Relationship; sometimes a resource | It connects a user and a post. A timestamp or independent lifecycle can justify treating the like as a resource. |
| Follow | Relationship; sometimes a resource | It connects two users and may have its own status or creation time. |

![Example resource model for users, posts, comments, likes and follows](../assets/03-resource-modeling-and-uri-design/03-photo-sharing-resource-model.png)

The resource model is a view of the API domain. It is not a required database schema. A many-to-many relationship may be implemented through a join table, but API consumers do not need to know that storage detail.

## 4. Give resources stable identifiers

A resource needs an identifier so consumers can refer to the same resource across requests.

For example:

```text
/users/7
/posts/42
/comments/99
```

Here, `7`, `42` and `99` identify individual resources within their respective collections.

### Prefer stable identity over mutable descriptive values

Suppose a user changes their username from `jane_old` to `jane_new`.

```text
Less stable identity:  /users/jane_old
Stable identity:       /users/7
```

The username is a descriptive attribute and may change. A stable user ID allows the API to keep referring to the same user after that change.

Practical guidance:

- Choose identifiers that remain stable for the resource's lifetime.
- Keep identifiers unique within the relevant resource namespace.
- Treat identifiers as opaque values in clients: clients should not infer business meaning from their internal format.
- Do not assume the API must expose the database's primary key. The API can choose a separate public identifier.
- Document identifier format and scope when consumers need to construct or store resource names.

A stable identifier is a design goal, not a rule that every API must use numeric IDs. An API may use UUIDs, slugs, natural keys or compound resource names, provided the identity and compatibility behaviour are clear.

## 5. Collections and individual resources

A **collection** represents a group of resources. An **item resource** identifies one member of that collection.

| Resource level | Example URI path | What it identifies |
|---|---|---|
| Collection | `/users` | The users collection. |
| Item | `/users/7` | One user identified by `7`. |
| Collection | `/posts` | The posts collection. |
| Item | `/posts/42` | One post identified by `42`. |

A common convention is to use plural nouns for collection paths and an identifier for an item path. This gives a predictable pattern:

```text
/{collection}
/{collection}/{resource_id}
```

Plural nouns are a widely used API design convention, not a special requirement imposed by URI syntax. Consistency matters more than the particular pluralization rule chosen.

This chapter focuses on the resource paths. Query parameters can further shape a collection request (for example, choosing a filter or sort order), but they do not usually define a different resource. That topic is covered in [Collection Queries and Pagination](../07-collection-queries-and-pagination/README.md).

![Collection and item resource URI patterns](../assets/03-resource-modeling-and-uri-design/04-collection-item-uri-patterns.png)

## 6. Model relationships with nested resource paths

A nested path can express that a child collection is being accessed through a parent resource.

For example:

```text
/posts/42/comments
```

This path identifies the comments collection associated with post `42`.

Nested paths are useful when the parent provides meaningful context for accessing the child collection:

```text
/users/7/posts
/posts/42/comments
/posts/42/likes
/users/7/followers
```

### Give independently addressable items a clear path

A comment may be listed through its parent post, but an individual comment can have its own stable address:

```text
/posts/42/comments     # comments belonging to post 42
/comments/99           # comment 99 itself
```

This avoids forcing every client to remember the entire parent path just to identify one comment.

### Avoid unnecessary nesting

Deep nesting can make paths long and couple resource access to every ancestor:

```text
Overly coupled example:
/users/7/posts/42/comments/99/likes

Shorter path when the comment is independently identified:
/comments/99/likes
```

There is no universal REST rule that limits a URI to one nested level. Treat shallow nesting as a design guideline: include the parent when it provides useful scope or context, but give an independently addressable resource a stable path of its own.

![Nested collections and direct item resource paths](../assets/03-resource-modeling-and-uri-design/05-nested-and-canonical-resource-paths.png)

## 7. Name paths after resources, not routine operations

A resource-oriented path normally names the thing being addressed. The HTTP method communicates the operation. This keeps the path vocabulary consistent as the API grows.

| Less resource-oriented | Resource-oriented path | Why the second is clearer |
|---|---|---|
| `/getUsers` | `/users` | The path identifies the users collection; the method conveys the operation. |
| `/createUser` | `/users` | Creation is an interaction with the users collection. |
| `/getOrder/42` | `/orders/42` | The path identifies order `42`. |
| `/deleteComment/99` | `/comments/99` | The path identifies comment `99`. |

This is a design convention, not an absolute ban on verbs in every URI. The meaning of each HTTP method is covered in [HTTP Methods and CRUD Semantics](../04-http-methods-and-crud-semantics/README.md). Some domain operations do not fit naturally into ordinary resource creation, retrieval, update or deletion. A deliberate custom operation can be appropriate, for example:

```text
/posts/42:archive
```

Use a custom action only when the behaviour cannot be expressed cleanly through the normal resource model. Prefer a resource or relationship model when the action creates or changes a meaningful piece of domain state. Google AIP-136 documents one established custom-method pattern; other API styles may choose different conventions.

![Resource-oriented path patterns compared with operation-oriented paths](../assets/03-resource-modeling-and-uri-design/06-resource-oriented-path-naming.png)

## 8. A practical URI design checklist

Before finalizing a resource path, ask:

- Does the path identify a domain resource rather than an implementation detail or database table?
- Is the collection name clear and consistent with the rest of the API?
- Does an individual resource have a stable identifier?
- Is a nested path useful because the parent provides real context?
- Can an important child resource also be addressed without an unnecessarily long ancestor chain?
- Have mutable values such as usernames or display names been separated from stable identity?
- Is a relationship being exposed as a resource only when its own data, lifecycle or behaviour justifies it?
- Are action-oriented paths reserved for operations that do not fit the resource model cleanly?

## 9. Common misconceptions

| Misconception | Correct understanding |
|---|---|
| Every noun must become a resource. | A noun is only a candidate. Some nouns are attributes; others describe relationships. |
| An API resource must map to one database table. | Resource models and storage schemas serve different purposes. |
| Every relationship needs its own endpoint. | Expose a relationship as a resource when it has meaningful identity, data, lifecycle or behaviour. |
| Nested URIs must mirror foreign keys exactly. | Nesting is an API design choice for expressing useful context, not a direct copy of database joins. |
| Resource paths must always be plural nouns. | Plural collection names are a common convention; consistency and clarity are the real goals. |
| REST forbids every verb in a URI. | Prefer resource-oriented paths, but deliberate custom methods can be used for actions that do not fit standard resource operations. |
| A username is always a good resource ID. | Usernames can change. Prefer a stable identifier when identity must persist. |

## 10. Quick revision

- **Resource modeling:** deciding which domain concepts an API exposes as resources.
- **Entity:** a concept that needs its own identity.
- **Attribute:** a value that describes an entity.
- **Relationship:** a connection between entities.
- **Association resource:** a relationship exposed independently because it has its own meaningful data or lifecycle.
- **Collection:** a group of resources, commonly represented by a plural path such as `/posts`.
- **Item resource:** one identified member, such as `/posts/42`.
- **Nested collection:** a child collection accessed through a parent, such as `/posts/42/comments`.
- **Stable identifier:** an identifier that does not change when descriptive attributes change.
- **URI design:** choose clear, consistent paths that describe resources and useful relationships.

## References

- [Roy T. Fielding - Architectural Styles and the Design of Network-based Software Architectures (2000), Chapter 5: REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) - Resource identification and the uniform interface.
- [RFC 3986 - Uniform Resource Identifier (URI): Generic Syntax](https://www.rfc-editor.org/rfc/rfc3986.html) - URI path and component syntax.
- [Google AIP-121 - Resource-oriented design](https://google.aip.dev/121) - Resource modeling concepts.
- [Google AIP-122 - Resource names](https://google.aip.dev/122) - Collection names, identifiers and nested resource names.
- [Google AIP-136 - Custom methods](https://google.aip.dev/136) - When and how to represent custom operations.
- [Microsoft REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) - Resource-oriented REST API design guidance.

---

← Previous [Resource Modeling and URI Design](../03-resource-modeling-and-uri-design/README.md) · Next → [HTTP Methods and CRUD Semantics](../04-http-methods-and-crud-semantics/README.md)

