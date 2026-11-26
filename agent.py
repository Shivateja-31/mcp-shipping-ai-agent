import asyncio
import json
import os

from dotenv import load_dotenv
from openai import OpenAI
from fastmcp import Client

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env")

# OpenRouter client
llm = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
)

# Free model router
MODEL = "openrouter/free"


def convert_tools(mcp_tools):
    """Convert MCP tools into OpenAI-compatible tool definitions."""

    converted = []

    for tool in mcp_tools:
        converted.append({
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.inputSchema,
            }
        })

    return converted


async def run_agent(user_prompt: str):

    # Start/connect to MCP server
    async with Client("my_mcp_server.py") as mcp_client:

        print("\n[Connected to MCP server]")

        # Discover tools from MCP
        mcp_tools = await mcp_client.list_tools()

        tools = convert_tools(mcp_tools)

        print("\nAvailable tools:")

        for tool in tools:
            print("-", tool["function"]["name"])

        # Conversation messages
        messages = [
            {
                "role": "system",
                "content": """
You are a helpful AI shipping assistant.

You have access to tools through MCP.

Rules:
- Use tools for shipping calculations.
- Use tools to check customer information.
- Never invent tool results.
- You may call multiple tools when needed.
- After receiving tool results, explain the answer clearly.
"""
            },
            {
                "role": "user",
                "content": user_prompt,
            }
        ]

        print("\n[Agent is thinking...]")

        # Agent loop
        for step in range(10):

            response = llm.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=tools,
                tool_choice="auto",
            )

            assistant_message = response.choices[0].message

            # If the model requests tool execution
            if assistant_message.tool_calls:

                # Save assistant tool-call message
                messages.append({
                    "role": "assistant",
                    "content": assistant_message.content,
                    "tool_calls": [
                        {
                            "id": call.id,
                            "type": "function",
                            "function": {
                                "name": call.function.name,
                                "arguments": call.function.arguments,
                            }
                        }
                        for call in assistant_message.tool_calls
                    ],
                })

                # Execute each tool
                for call in assistant_message.tool_calls:

                    tool_name = call.function.name

                    try:
                        arguments = json.loads(
                            call.function.arguments or "{}"
                        )
                    except json.JSONDecodeError:
                        arguments = {}

                    print(f"\n[Tool requested] {tool_name}")
                    print("[Arguments]", arguments)

                    # Execute tool through MCP
                    try:
                        result = await mcp_client.call_tool(
                            tool_name,
                            arguments,
                        )

                        # Extract result text
                        result_text = "\n".join(
                            item.text
                            for item in result.content
                            if getattr(item, "text", None)
                        )

                        if not result_text:
                            result_text = str(result)

                        print("[Tool result]", result_text)

                    except Exception as error:
                        result_text = f"Tool execution failed: {error}"
                        print("[Tool error]", result_text)

                    # Send tool result back to model
                    messages.append({
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": result_text,
                    })

                # Model continues reasoning
                continue

            # Final response
            print("\n" + "=" * 60)
            print("FINAL ANSWER")
            print("=" * 60)

            print(assistant_message.content or "No answer returned.")

            print("=" * 60)
            return

        print("\nAgent stopped: maximum tool steps reached.")


async def main():

    print("=" * 60)
    print("          MCP SHIPPING AI AGENT")
    print("=" * 60)

    question = input("\nAsk your AI agent: ")

    await run_agent(question)


if __name__ == "__main__":
    asyncio.run(main())