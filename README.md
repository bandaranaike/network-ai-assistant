# Network AI Assistant

Network AI Assistant is an AI-powered service intended to help network administrators work with DHCP, DNS, and IP address management (IPAM) through natural-language conversations.

The project is in an early stage. The current application provides a FastAPI chat API and an LLM provider interface. Its DHCP subnet summary tool uses mock data; it does not yet connect to a live network-management API. DNS/IPAM integrations, document retrieval, and network changes are future capabilities.

## Current capabilities

- FastAPI health and chat endpoints.
- Provider modules for OpenAI-compatible APIs, Groq, and Gemini.
- A DHCP subnet summary tool backed by sample data for `192.168.10.0/24`.
- Tenant context passed from the chat request to the DHCP tool.

The repository's product goals, current status, architecture, and safety expectations are documented in the [`.ai` project knowledge center](.ai/README.md).

## Run with Docker Compose

1. Create your local environment file:

   ```sh
   cp .env.example .env
   ```

2. Edit `.env` and set a valid provider key and model. The example uses OpenAI-compatible environment names:

   ```dotenv
   OPENAI_API_KEY=your_api_key
   OPENAI_MODEL=your_supported_model
   ```

   `LLM_API_KEY` and `LLM_MODEL` are also supported. To select a provider, set `LLM_PROVIDER` to `openai`, `groq`, or `gemini`. The default is `openai`.

3. Build and start the service:

   ```sh
   docker compose up --build
   ```

The API is available at `http://localhost:8000`. Interactive API documentation is available at `http://localhost:8000/docs`.

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/` | Application status |
| `GET` | `/health` | Health check |
| `POST` | `/api/v1/chat` | Send a message to the assistant |

Example chat request:

```sh
curl -X POST http://localhost:8000/api/v1/chat \
  -H 'Content-Type: application/json' \
  -d '{"message":"Show DHCP utilization for 192.168.10.0/24","tenant_id":"example-tenant"}'
```

The chat endpoint returns an answer and the names of any tools called. The sample DHCP response is mock data and should not be treated as live infrastructure state.

## Configuration

Settings are read from environment variables and `.env` in local development. Do not commit `.env` or put real credentials in examples.

| Variable | Purpose |
| --- | --- |
| `LLM_PROVIDER` | Provider selection: `openai`, `groq`, or `gemini` (defaults to `openai`) |
| `LLM_API_KEY` / `OPENAI_API_KEY` | Provider API key |
| `LLM_MODEL` / `OPENAI_MODEL` | Model identifier |
| `LLM_BASE_URL` | Optional API base URL for the OpenAI-compatible provider |
| `NETWORK_API_BASE_URL` | Reserved for the future network-management API integration |
| `NETWORK_API_TOKEN` | Reserved for the future network-management API integration |

## Project structure

```text
app/
  api/        HTTP routes
  core/       Application settings
  llm/        Provider interface and provider integrations
  schemas/    Request and response models
  services/   Conversation and tool orchestration
  tools/      Tool schemas and network operations
.ai/          Product, architecture, engineering, and safety guidance
```

## Safety and current limitations

- The DHCP tool returns hard-coded sample data and is not connected to a management system.
- Treat model output and tool results according to the safety guidance in [`.ai/security-and-operations.md`](.ai/security-and-operations.md).
- No infrastructure modification operations are currently provided.
- PostgreSQL with pgvector, Ollama, and LangGraph are roadmap technologies, not current dependencies of the service architecture.
