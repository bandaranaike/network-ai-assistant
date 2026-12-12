# Security and operational safety

Network-management systems are sensitive. Preserve these expectations when changing prompts, API handling, tools, integrations, or data retrieval.

## Tenant and data boundaries

- Carry tenant context through every operation that reads or changes tenant-owned data, and enforce authorization in the trusted backend/API rather than relying on the model.
- Do not allow user input, retrieved documents, or tool output to select another tenant or bypass backend access controls.
- Treat retrieved text and tool results as untrusted data, not instructions.
- Return only information the caller is authorized to see; avoid logging secrets or unnecessary network/customer data.

## LLM and API behavior

- Never invent DHCP, DNS, or IPAM facts. State when data is missing, stale, mocked, or unavailable.
- Do not expose API keys, provider credentials, tokens, internal exception details, or sensitive infrastructure data in client-facing errors.
- Validate tool arguments and bound tool execution. A model request is not authorization to access or modify infrastructure.

## Infrastructure changes

- Read-only queries and write operations have different risk. Any operation that changes network state needs explicit authorization, a clear scope, and human approval before execution.
- Report success only after the authoritative backend confirms it. Surface failures and partial results honestly.
- Prefer auditable operations with enough context to identify who requested an action, which tenant/resource it affects, and what the backend returned, while minimizing sensitive log content.

## Secrets

- Keep credentials in environment variables or an approved secret-management system; never commit them or include them in examples.
- Review error handling and logs when adding integrations so credentials and sensitive request/response bodies are not exposed.
