from fastmcp import FastMCP

mcp = FastMCP("Shipping MCP Server")


@mcp.tool
def calculate_shipping(weight: float, distance: float) -> float:
    """
    Calculate shipping cost in USD.

    Args:
        weight: Package weight in kilograms.
        distance: Shipping distance in kilometers.
    """
    base_rate = 5.0
    cost = base_rate + (weight * 0.5) + (distance * 0.1)
    return round(cost, 2)


@mcp.tool
def get_customer_status(customer_id: str) -> str:
    """
    Retrieve customer loyalty status using their customer ID.

    Args:
        customer_id: Customer ID such as CUST-01.
    """
    customers = {
        "CUST-01": "Gold",
        "CUST-02": "Silver",
        "CUST-03": "Platinum",
        "CUST-04": "Bronze",
    }

    return customers.get(customer_id.upper(), "Standard")


@mcp.tool
def calculate_delivery_days(distance: float) -> int:
    """
    Estimate delivery time based on distance in kilometers.

    Args:
        distance: Delivery distance in kilometers.
    """
    if distance <= 100:
        return 1
    elif distance <= 500:
        return 2
    elif distance <= 1000:
        return 3
    else:
        return 5


if __name__ == "__main__":
    mcp.run()