# Collection Queries and Pagination

> [!NOTE]
>
> **Section:** [REST API Design Like a Senior Engineer](https://youtu.be/BvtIqaiabJA) - By System Design Lab (33:17-34:59: filtering and sorting; 1:04:10-1:12:17: pagination).
>
> **Purpose:** Learn how to design collection endpoints that let clients filter, sort and retrieve large result sets in manageable pages.

[← Back to REST API Fundamentals Repo](https://github.com/Priya200227/api-and-backend-development/tree/main/03-rest-api-fundamentals)

## Overview

Collection endpoints may return very large result sets. Clients need ways to narrow the results, choose an order and retrieve data in smaller portions.

- **Filtering** chooses which resources match.
- **Sorting** defines the order of matching resources.
- **Pagination** divides the ordered results into pages.

This chapter focuses on API design choices. Query-string syntax is covered in [HTTP Fundamentals - URL, URI and Query Parameters](../../02-http-fundamentals/06-url-uri-and-query-parameters/README.md).

## 1. Filtering and sorting

Example collection request:

```http
GET /posts?author_id=7&status=published&sort=-created_at&limit=20
```

| Parameter | Purpose |
|---|---|
| `author_id` | Return posts belonging to one author. |
| `status` | Return posts with a selected status. |
| `sort` | Choose the result order. |
| `limit` | Set the maximum number of items requested for this page. |

Names and syntax are API conventions, not universal REST requirements. Document supported filters, sort fields, defaults and how multiple filters combine.

**Design rules:**

- Support filters that serve real client needs; do not expose every database field automatically.
- Allow-list filter and sort fields rather than accepting arbitrary field names.
- Use a deterministic sort order. Add a unique tie-breaker such as `id` when the primary sort field can contain duplicates. For example: `created_at DESC, id DESC`.
- Apply filtering and sorting on the server/data store, not after sending the entire collection to the client.

## 2. Why paginate?

Pagination returns a collection in smaller portions instead of sending every matching resource at once. It limits response size and lets clients load data progressively.

Document a default page size and enforce a maximum. Treat the requested limit as a maximum: the server may return fewer items.

## 3. Offset and page-number pagination

Offset pagination skips a number of matching items and returns the next group:

```http
GET /posts?limit=20&offset=40
```

This asks for up to 20 items after the first 40. Page-number pagination is a friendlier variation, for example `?page=3&page_size=20`.

**Useful when:** lists are relatively small or stable and users need to jump to a numbered page, such as an admin table.

**Limitations:** deep offsets can become slower. When records are inserted or deleted near the beginning of a changing collection, later pages can repeat or skip items. Page numbers may also require a total count, which can add query cost for large collections.

## 4. Cursor pagination

Cursor pagination uses a continuation marker to tell the server where to continue. The client does not calculate an offset or interpret the cursor's contents.

```http
GET /posts?limit=20&cursor=opaque-token
```

A response can include the next cursor:

```json
{
  "data": [
    {"id": 42, "title": "First post"},
    {"id": 41, "title": "Second post"}
  ],
  "next_cursor": "next-opaque-token"
}
```

The client sends `next_cursor` with the next request. When there is no next page, the API should consistently indicate that no cursor remains (for example, by omitting the field or returning `null`, as documented).

A cursor commonly represents the last item's sort values, such as `(created_at, id)`. The unique tie-breaker makes the position unambiguous. Cursor tokens should be treated as **opaque**. The API should document whether tokens expire and require the same filters and sort order on subsequent requests.

**Useful when:** serving feeds or large collections that change frequently. With a suitable index and stable ordering, cursor pagination can avoid the growing cost of deep offsets.

**Limitation:** clients generally cannot jump directly to page 50; they continue from a cursor.

## 5. Choosing a strategy

| Situation | Suitable starting point |
|---|---|
| Small list or admin table with numbered-page navigation | Offset / page-number pagination |
| Activity feed or large, frequently changing collection | Cursor pagination |
| Incremental sync such as “what changed since my last check?” | Server-issued continuation token or cursor |

There is no single best strategy for every endpoint. Choose based on how clients navigate the collection and how often its contents change.

![Filter, sort and paginate a collection in the correct sequence](../assets/06-collection-queries-and-pagination/01-filter-sort-paginate-flow.png)

![Offset and cursor pagination compared](../assets/06-collection-queries-and-pagination/02-offset-vs-cursor-pagination.png)

## Common mistakes

- Returning an unbounded collection instead of enforcing a page-size limit.
- Allowing arbitrary filter or sort fields.
- Sorting only by a non-unique field, which can make page boundaries inconsistent.
- Paginating before filtering and sorting. Use **filter → sort → paginate**.
- Treating a cursor as a number or decoding it in the client.
- Changing filters or sort order while following a cursor instead of starting a new sequence.

## Quick revision

- **Filter:** which resources match?
- **Sort:** in what order?
- **Paginate:** which portion should this response return?
- **Offset:** simple and supports page jumps, but can be costly at depth and unstable as collections change.
- **Cursor:** continues from a server-issued position; useful for feeds, but does not jump to arbitrary page numbers.
- Always use a stable order and apply **filter → sort → paginate**.

> [!NOTE]
>
> **FastAPI connection:** Later, values such as `limit`, `offset`, `cursor`, filters and sort options will become typed query parameters. FastAPI helps declare and validate those inputs; the application and data layer implement the actual query and pagination logic.

## References

- [Google AIP-158 - Pagination](https://google.aip.dev/158) - page sizes, page tokens and token opacity.
- [Microsoft REST API Guidelines - Collections and pagination](https://github.com/microsoft/api-guidelines/blob/vNext/graph/articles/collections.md) - filtering, sorting, stable ordering and pagination.
- [FastAPI - Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/) - how query parameters are declared and validated in FastAPI.

---

← Previous [Validation and Error Handling](../05-validation-and-error-handling/README.md) · Next → [API Security, Authentication and Authorization](../07-api-security-authentication-and-authorization/README.md)

