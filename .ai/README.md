# Project knowledge center

This directory holds durable product, architecture, and engineering context for the Network AI Assistant. Start here at the beginning of a task, then read the topic files relevant to the code or decision being changed.

## Documents

- [`project_guide.md`](project_guide.md) — original project overview, core capabilities, technology direction, and objective.
- [`project-context.md`](project-context.md) — product scope and the distinction between current implementation and planned capabilities.
- [`architecture.md`](architecture.md) — current service layout, request flow, and integration boundaries based on the repository.
- [`engineering-guidelines.md`](engineering-guidelines.md) — conventions for making and documenting changes in this codebase.
- [`security-and-operations.md`](security-and-operations.md) — security and safety expectations for LLM, tenant, and network-operation behavior.

## How to use this knowledge

1. Read [`../AGENTS.md`](../AGENTS.md) for repository-wide task instructions.
2. Read this index and choose the documents that match the task. For API or service work, read the architecture and engineering guidelines; for tools or network operations, also read security and operations.
3. Check the current source and configuration before relying on descriptive documents. Code is the source of truth for implemented behavior; the project guide records intended direction.
4. If work changes durable project facts or conventions, update the affected knowledge document in the same change. Keep statements scoped to what has actually been implemented.

These documents are guidance, not a substitute for the user's specific requirements or for inspecting affected code.
