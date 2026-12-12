# Product context and delivery status

## Purpose

Network AI Assistant aims to help enterprise network administrators work with DHCP, DNS, and IPAM systems through natural-language questions. The intended platform combines live operational data, technical-document retrieval, troubleshooting support, and carefully controlled operations.

The core objective from [`project_guide.md`](project_guide.md) is a secure, scalable, provider-independent AI platform for network administration.

## Capability areas

- **Conversational network assistance:** answer questions about DHCP, DNS, and IPAM using management APIs.
- **Knowledge retrieval:** search technical documentation, manuals, and troubleshooting guides.
- **Troubleshooting:** use configuration, logs, and infrastructure information to identify possible issues and recommend responses.
- **Controlled execution:** permit approved management operations only with appropriate authorization and human approval.
- **Deployment flexibility:** support cloud LLMs first, with local model support as a future direction.

## Current implementation snapshot

The repository currently contains a small Python/FastAPI application with health routes, a chat route, LLM-related modules, and a DHCP subnet summary tool. The DHCP tool currently returns hard-coded mock data; it is not yet connected to a management API. DNS/IPAM integrations, document retrieval, and infrastructure modifications are not established by the current implementation.

The guide lists PostgreSQL with pgvector, Ollama, and LangGraph as planned technologies. Treat these as roadmap context unless source/configuration confirms their adoption. Existing dependencies and code may evolve independently of this snapshot.

## Product principles

- Present operational facts only when supported by tool or backend results.
- Make uncertainty and unavailable data clear to the administrator.
- Keep tenants and their data isolated.
- Treat infrastructure changes as privileged operations requiring explicit authorization and human approval.
- Keep the LLM provider boundary adaptable where practical.
