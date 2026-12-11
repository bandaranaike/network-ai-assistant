import json

from app.llm.provider import llm_client
from app.llm.prompts import SYSTEM_PROMPT
from app.core.config import settings
from app.tools.registry import DHCP_TOOLS
from app.tools.dhcp import get_dhcp_subnet_summary


async def execute_tool(
    name: str,
    arguments: dict,
    tenant_id: str
):
    if name == "get_dhcp_subnet_summary":
        return await get_dhcp_subnet_summary(
            subnet=arguments["subnet"],
            tenant_id=tenant_id
        )

    raise ValueError(f"Unsupported tool: {name}")


async def process_message(
    message: str,
    tenant_id: str
):
    response = await llm_client.responses.create(
        model=settings.openai_model,
        instructions=SYSTEM_PROMPT,
        input=message,
        tools=DHCP_TOOLS
    )

    # Allow a limited number of tool calls.
    for _ in range(3):

        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not function_calls:
            return {
                "answer": response.output_text,
                "tool_calls": []
            }

        tool_outputs = []
        executed_tools = []

        for call in function_calls:

            arguments = json.loads(call.arguments)

            result = await execute_tool(
                name=call.name,
                arguments=arguments,
                tenant_id=tenant_id
            )

            executed_tools.append(call.name)

            tool_outputs.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": json.dumps(result)
            })

        response = await llm_client.responses.create(
            model=settings.openai_model,
            previous_response_id=response.id,
            input=tool_outputs,
            tools=DHCP_TOOLS
        )

        if not any(
            item.type == "function_call"
            for item in response.output
        ):
            return {
                "answer": response.output_text,
                "tool_calls": executed_tools
            }

    raise RuntimeError("Maximum tool execution rounds exceeded")