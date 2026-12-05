# Resource Modeling and URI Design

> [!NOTE]
>
> **Purpose:** Learn how to identify the resources an API should expose and give them clear, stable, and consistent URI paths.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

Resource modeling starts with the concepts an application needs to expose, not with a list of URLs or a copy of its database tables.

**Resource modeling** identifies those concepts and their relationships. **URI design** gives the exposed resources clear identifiers.

## 1. Start with the domain

Look at the application's use cases and business concepts. Classify the important concepts as entities, attributes or relationships.

| Concept | Meaning | Example |
|---|---|---|
| **Entity** | A concept that needs its own identity. | User, post, order. |
| **Attribute** | A value that describes an entity. | Username, title, price. |
| **Relationship** | A connection between entities. | A user authors posts; a post has comments. |

Not every noun needs to become a resource. An attribute normally belongs to another resource. A relationship may be exposed independently when it has its own meaningful data or lifecycle.

![Classifying domain concepts as entities, attributes and relationships](../assets/03-resource-modeling-and-uri-design/02-entities-attributes-and-relationships.png)

## 2. Build a simple resource model

Consider a photo-sharing application:

- Users have profiles.
- Users create posts.
- Posts can have comments.
- Users can like posts.

Users, posts and comments are clear resource candidates. A like may be a relationship, or a resource if it needs its own identity or data, such as a creation timestamp.

![Example resource model for users, posts, comments, likes and follows](../assets/03-resource-modeling-and-uri-design/03-photo-sharing-resource-model.png)

The API resource model does not have to match the database schema. A database may use several tables to store information that the API exposes as one resource.

## 3. Use stable identifiers

A resource needs an identifier so clients can refer to it consistently.

```text
/users/7
/posts/42
/comments/99
```

Prefer identifiers that remain stable when descriptive values change. For example, a username may change, while a user ID can continue identifying the same user.

Identifiers may be numeric IDs, UUIDs or other values. The important point is that their meaning and stability are clear to API consumers.

## 4. Design collection and item paths

A **collection** identifies a group of resources. An **item path** identifies one resource in that collection.

| Resource | Example path |
|---|---|
| Users collection | `/users` |
| One user | `/users/7` |
| Posts collection | `/posts` |
| One post | `/posts/42` |

A common pattern is:

```text
/{collection}
/{collection}/{resource_id}
```

Plural nouns for collections are a common convention, not a strict REST requirement. Consistency and clarity matter most.

![Collection and item resource URI patterns](../assets/03-resource-modeling-and-uri-design/04-collection-item-uri-patterns.png)

Filtering, sorting and pagination are handled separately in [Collection Queries and Pagination](../06-collection-queries-and-pagination/README.md).

## 5. Use nested paths when the relationship provides context

A nested path can identify a child collection within a parent resource:

```text
/posts/42/comments
/users/7/posts
```

An individual comment can still have its own direct path:

```text
/comments/99
```

Avoid unnecessary deep nesting. Include a parent in the path when it provides useful context, but give independently addressable resources clear identifiers of their own.

![Nested collections and direct item resource paths](../assets/03-resource-modeling-and-uri-design/05-nested-and-canonical-resource-paths.png)

## 6. Prefer resource names over routine action names

The path should normally identify the resource; the HTTP method expresses what the client wants to do.

| Avoid | Prefer |
|---|---|
| `/getUsers` | `/users` |
| `/createUser` | `/users` |
| `/getOrder/42` | `/orders/42` |
| `/deleteComment/99` | `/comments/99` |

This is a design convention, not an absolute ban on custom actions. When an operation does not fit naturally into ordinary resource interactions, a documented custom action may be appropriate. See [HTTP Methods and CRUD Semantics](../04-http-methods-and-crud-semantics/README.md).

## Quick revision

- Start with domain concepts, not database tables.
- Distinguish entities, attributes and relationships.
- Expose a relationship separately only when it needs its own identity or lifecycle.
- Use stable identifiers for individual resources.
- Use clear collection, item and nested paths.
- Keep paths consistent and avoid unnecessary nesting.

## References

- [Google AIP-121 - Resource-oriented design](https://google.aip.dev/121)
- [Google AIP-122 - Resource names](https://google.aip.dev/122)
- [Roy T. Fielding - REST architectural style](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)

---

← Previous [REST Architectural Constraints](../02-rest-architectural-constraints/README.md) · Next → [HTTP Methods and CRUD Semantics](../04-http-methods-and-crud-semantics/README.md)
