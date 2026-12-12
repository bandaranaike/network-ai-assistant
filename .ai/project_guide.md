**Network AI Assistant** is an AI-powered network management assistant designed to simplify the management and troubleshooting of enterprise DHCP, DNS, and IPAM infrastructure.

The project aims to allow network administrators to interact with network infrastructure using natural language instead of manually searching through configurations, logs, and operational data.

**Core capabilities:**

1. **AI Network Assistant:** Ask natural-language questions about DHCP, DNS, and IPAM and retrieve real-time information through existing management APIs.
2. **RAG Knowledge Engine:** Search technical documentation, operational manuals, and troubleshooting guides using AI.
3. **AI Troubleshooting Agent:** Analyse network configurations, logs, and infrastructure information to identify potential issues and recommend solutions.
4. **Controlled Tool Execution:** Allow AI to perform approved network management operations with proper authorization and human approval.
5. **Enterprise Deployment:** Support cloud-based LLMs initially, with future support for locally hosted models for secure, restricted environments.

**Technology stack:**

- Python, FastAPI – AI service
- Laravel / Node.js – Existing backend APIs
- Groq, OpenAI, Google Gemini – LLM providers
- Docker – Development and deployment
- PostgreSQL + pgvector – Planned knowledge retrieval
- Ollama – Planned local LLM deployment
- LangGraph – Planned agent orchestration

**Main objective:** Build a secure, scalable, provider-independent AI platform that makes complex network administration easier through conversational AI, intelligent knowledge retrieval, and controlled automation.