# Engineering guidelines

## Change scope

- Keep changes focused on the requested behavior and preserve existing public API contracts unless the task calls for changing them.
- Follow the existing Python/FastAPI structure and inspect nearby code before introducing a new abstraction or dependency.
- Keep provider-specific behavior in the LLM integration layer and network-system calls in tools/integration code rather than embedding them in HTTP handlers.
- Validate external inputs at the boundary and handle expected integration failures without leaking internal details to API clients.

## Configuration and integrations

- Make environment-specific values configurable; do not hard-code credentials, tenant identifiers, service URLs, or live infrastructure data.
- Keep mock behavior clearly identified. Do not silently replace a mock with an unverified live call or imply mock results are authoritative.
- Keep tool schemas and dispatch behavior consistent: every advertised operation should have a deliberate implementation and bounded inputs.

## Documentation

- Update relevant `.ai` knowledge documents when durable architecture, product scope, or safety behavior changes.
- Mark roadmap items and incomplete integrations as such.
- Keep examples free of real secrets and customer network data.
