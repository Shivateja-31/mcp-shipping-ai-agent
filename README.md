# MCP-Powered AI Shipping Agent

An AI agent built with **Python, Model Context Protocol (MCP), FastMCP, and OpenRouter**. The agent understands natural-language requests and dynamically selects tools to perform tasks.

## Features

- **AI-powered natural language interaction**
- **MCP tool discovery and execution**
- **Shipping cost calculator**
- **Customer loyalty status lookup**
- **Delivery time estimator**
- **OpenRouter LLM integration**

## Tech Stack

- **Python**
- **Model Context Protocol (MCP)**
- **FastMCP**
- **OpenRouter API**
- **OpenAI-compatible SDK**

## Tools

| Tool | Description |
|---|---|
| `calculate_shipping` | Calculates shipping costs using package weight and distance |
| `get_customer_status` | Retrieves customer loyalty status |
| `calculate_delivery_days` | Estimates delivery duration |

## Architecture

**User Prompt → LLM (OpenRouter) → MCP Client → MCP Server → Python Tools → Results → LLM → Final Response**

## Setup

1. **Clone the repository.**
2. **Create a virtual environment.**
3. **Install dependencies.**
4. **Configure your `.env` file.**
5. **Run the agent.**

## Environment Variables

```env
OPENROUTER_API_KEY=your_api_key_here
```

**Never commit your actual API key.**

## Example

**Input:**

Calculate shipping for a 15 kg package over 200 km and check customer CUST-01.

**Output:**

- **Shipping Cost:** $32.50
- **Customer Loyalty:** Gold
- **Estimated Delivery:** 2 days

## Project Status

**Working prototype** demonstrating MCP-based AI tool orchestration.
