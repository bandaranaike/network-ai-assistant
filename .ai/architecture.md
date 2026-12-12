# Architecture

This document describes the repository's observed structure. Verify it against source before making architectural changes.

## Current request path

1. `app/main.py` creates the FastAPI application, exposes `/` and `/health`, and includes the chat router.
2. `app/api/chat.py` accepts `POST /api/v1/chat` using the chat request/response schemas and calls the conversation service.
3. `app/services/conversation.py` coordinates an LLM request and, when returned, function/tool calls.
4. `app/tools/registry.py` defines the DHCP subnet summary function schema; `app/tools/dhcp.py` currently serves mock subnet data.
5. `app/core/config.py` defines environment-backed settings.

The `app/llm/` directory contains provider interfaces and provider-specific modules. Inspect the current factory and provider implementations before extending them; they are in active development.

## Boundaries and direction

- **API layer:** HTTP routing, input/output schema use, and safe client-facing errors.
- **Service layer:** conversation orchestration and tool dispatch.
- **LLM layer:** provider-specific communication behind a replaceable integration boundary.
- **Tools layer:** explicit schemas and isolated integrations with network-management systems.
- **Core configuration:** environment-driven application settings; secrets belong in environment/configuration systems, not source control.

The intended future system may add document retrieval, real DHCP/DNS/IPAM management API integrations, local model hosting, and graph-based orchestration. Those are directions, not assumptions about current runtime behavior.

## Keep implementation and documentation aligned

When changing a request path, tool schema, provider boundary, or integration, inspect its callers and configuration. Update this document if the high-level flow or module responsibility changes. Avoid documenting a mock as a live integration or a planned service as available.
