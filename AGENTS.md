# Instructions for contributors and AI agents

Before starting a task, read [`.ai/README.md`](.ai/README.md). It is the entry point to the project knowledge center and explains which guidance applies to each kind of work.

Use the project guide and knowledge center as context, while treating the current source code as authoritative for what is implemented. In particular, keep planned capabilities clearly identified as planned; do not describe them as existing behavior.

For each task:

1. Read the relevant `.ai` topic files linked from `.ai/README.md` before changing that area.
2. Inspect the related code and configuration, since the knowledge center can lag behind implementation.
3. Preserve the security principles in `.ai/security-and-operations.md`, especially tenant isolation, secret handling, truthful reporting of tool results, and human authorization for infrastructure changes.
4. When a change makes guidance inaccurate, update the corresponding `.ai` file in the same task. Keep `.ai/README.md` links and topic descriptions current.
5. Follow the user's request and repository-specific instructions. Do not assume technologies listed as planned in `.ai/project-context.md` are already part of the implementation.

The `.ai` directory is the maintained project knowledge center. Keep durable project context there rather than adding task-specific notes to this file.
