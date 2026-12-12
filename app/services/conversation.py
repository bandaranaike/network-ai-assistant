import json

from app.llm.factory import get_llm_provider
from app.llm.prompts import SYSTEM_PROMPT
from app.tools.registry import DHCP_TOOLS
from app.tools.dhcp import get_dhcp_subnet_summary


async def execute_tool(name: str, arguments: dict, tenant_id: str):
    if name == "get_dhcp_subnet_summary":
        return await get_dhcp_subnet_summary(
            subnet=arguments["subnet"],
            tenant_id=tenant_id,
        )

    raise ValueError(f"Unsupported tool: {name}")


async def process_message(message: str, tenant_id: str):
    provider = get_llm_provider()
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": message},
    ]
    executed_tools = []

    # Allow a limited number of tool-call rounds.
    for _ in range(3):
        response = await provider.generate(messages, tools=DHCP_TOOLS)
        function_calls = response["tool_calls"]

        if not function_calls:
            return {
                "answer": response["content"] or "",
                "tool_calls": executed_tools,
            }

        messages.append({
            "role": "assistant",
            "content": response["content"],
            "tool_calls": [
                {
                    "id": call["id"],
                    "type": "function",
                    "function": {
                        "name": call["name"],
                        "arguments": call["arguments"],
                    },
                }
                for call in function_calls
            ],
        })

        for call in function_calls:
            arguments = json.loads(call["arguments"])
            result = await execute_tool(
                name=call["name"],
                arguments=arguments,
                tenant_id=tenant_id,
            )
            executed_tools.append(call["name"])
            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": json.dumps(result),
            })

    raise RuntimeError("Maximum tool execution rounds exceeded")
