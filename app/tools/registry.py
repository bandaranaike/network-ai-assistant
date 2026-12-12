DHCP_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_dhcp_subnet_summary",
            "description": (
                "Retrieve DHCP subnet statistics, including "
                "active leases, available addresses and utilisation."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "subnet": {
                        "type": "string",
                        "description": "IPv4 subnet in CIDR notation"
                    }
                },
                "required": ["subnet"],
                "additionalProperties": False
            }
        }
    }
]
