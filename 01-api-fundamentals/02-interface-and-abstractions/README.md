# 02. Interfaces and Abstractions

## 1. Why this topic matters

An API is useful because it provides a defined boundary between a consumer and a provider. Two ideas help explain that boundary:

- **Interface:** defines how a component can be used.
- **Abstraction:** exposes essential behaviour while hiding unnecessary implementation detail.

These ideas are related, but they are not identical.

## 2. What is an interface?

An **interface** is a defined set of operations and expectations through which one component interacts with another.

An interface may specify:

- Operation or method names.
- Inputs and their types.
- Outputs and their types.
- Preconditions and postconditions.
- Possible errors.
- Behavioural guarantees.

For example, a payment service might expose an operation conceptually similar to:

```text
charge(amount, currency, payment_method) -> payment_result
```

The consumer needs to know how to call the operation and interpret its result. It does not need to know which payment processor, database, or internal algorithm is used.

![Interfaces and Abstractions](../assets/02-interfaces-and-abstractions.png)

## 3. What is abstraction?

**Abstraction** means presenting the essential capabilities of a system while hiding details that a consumer does not need to manage.

Consider a car:

- The driver uses the steering wheel, accelerator, and brake.
- The driver does not directly control every internal engine process.
- The controls provide a simpler way to operate a complex system.

Software abstractions work similarly. A caller uses a defined operation instead of managing every internal step.

## 4. Interface vs. implementation

```mermaid
flowchart LR
    A[Consumer] -->|Uses documented operations| B[Interface / API contract]
    B --> C[Implementation]
    C --> D[Database]
    C --> E[Business rules]
    C --> F[External services]
```

The interface is the visible boundary. The implementation contains the internal logic and dependencies.

| Interface / contract | Implementation |
|---|---|
| What operations are available | How operations are performed |
| Inputs and outputs | Algorithms and internal processing |
| Behavioural guarantees | Internal data structures |
| Errors consumers may handle | Internal dependencies and infrastructure |
| Intended to be stable and documented | Can change behind a compatible contract |

## 5. Without an abstraction vs. with an abstraction

### Direct dependency

```mermaid
flowchart TD
    A[Client] --> B[Provider's internal database schema]
    A --> C[Provider's business logic]
    A --> D[Provider's internal services]
```

The consumer knows too much about the provider. Internal changes can break the consumer.

### Contract-based interaction

```mermaid
flowchart TD
    A[Client] --> B[Published API contract]
    B --> C[Provider implementation]
    C --> D[(Database)]
    C --> E[Business logic]
    C --> F[Other services]
```

The consumer depends on the published contract rather than on internal implementation details.

## 6. Why abstraction is valuable

1. **Reduced coupling:** consumers do not need to know internal details.
2. **Maintainability:** providers can refactor internals while preserving the contract.
3. **Substitutability:** an implementation may be replaced if it continues to honour the same contract and behaviour.
4. **Security boundary:** consumers can be given only the operations and data they are permitted to use.
5. **Consistency:** multiple consumers can interact with the same capability through a common interface.

Abstraction does not automatically guarantee security, compatibility, or good design. Those require deliberate contract design, access controls, and testing.

## 7. A practical software example

Imagine a reporting application that needs customer information.

A poor design would make the reporting application connect directly to another application's internal tables and depend on their exact structure.

A better design exposes a documented operation such as:

```text
get_customer(customer_id) -> Customer
```

The provider can later move from one database to another, reorganize tables, or introduce caching without requiring the consumer to change—provided the externally visible contract and behaviour remain compatible.

## 8. API contract and compatibility

A contract is more than a function name. It includes the meaning of the operation, input constraints, output schema, errors, and guarantees.

Changes can affect consumers differently:

- **Potentially compatible:** adding an optional response field, depending on consumer behaviour and the contract.
- **Potentially breaking:** renaming a required field, changing its type, removing an operation, or changing established semantics.
- **Behavioural breaking change:** keeping the same schema but changing what an operation means.

Compatibility must be evaluated against the documented contract and actual consumer expectations.

## 9. Common misconceptions

- **Interface and abstraction are synonyms.** They are related, but an interface defines the interaction boundary while abstraction hides complexity.
- **An API hides absolutely everything.** It hides implementation details, but it must expose enough information for consumers to use it correctly.
- **A stable interface means the implementation never changes.** The implementation can change extensively behind a compatible contract.
- **An API automatically makes a system secure.** Security requires authentication, authorization, validation, and other controls.

## 10. Quick revision

1. Define an interface in the context of software.
2. Explain abstraction using a non-software example.
3. Why should consumers depend on contracts rather than internal database schemas?
4. Give an example of a breaking API change.
5. Can an implementation change without changing its API? Under what condition?

## References

- [Microsoft: API design guidance](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
- [Martin Fowler: GUI Architectures (discussion of boundaries and interfaces)](https://martinfowler.com/eaaDev/uiArchs.html)
- [Python documentation: Protocols and structural subtyping](https://docs.python.org/3/library/typing.html)

## Navigation

[← Previous: What Is an API?](../01-what-is-an-api/README.md) · [API Fundamentals](../README.md) · [Next: Client–Server Architecture →](../03-client-server-architecture/README.md)

