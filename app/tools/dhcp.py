from typing import Any


async def get_dhcp_subnet_summary(
    subnet: str,
    tenant_id: str
) -> dict[str, Any]:

    # TODO:
    # Replace this mock implementation with
    # an authenticated call to the existing
    # DHCP management API.

    mock_data = {
        "192.168.10.0/24": {
            "subnet": "192.168.10.0/24",
            "total_addresses": 254,
            "active_leases": 198,
            "available_addresses": 56,
            "utilization": 77.95,
            "status": "active"
        }
    }

    result = mock_data.get(subnet)

    if not result:
        return {
            "success": False,
            "message": "Subnet not found",
            "subnet": subnet
        }

    return {
        "success": True,
        "tenant_id": tenant_id,
        "data": result
    }