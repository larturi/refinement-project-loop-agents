from google.adk.agents import Agent
from google.adk.tools import FunctionTool


def exit_loop():
    return {
        "status": "approved",
        "message": "Story approved. Exiting refinement loop."
    }


def build_refiner():
    return Agent(
        name="RefinerAgent",
        model="gemini-2.5-flash-lite",
        instruction="""
You are a story refiner.

Story Draft:
{current_story}

Critique:
{critique}

- If critique is EXACTLY "APPROVED", call exit_loop().
- Otherwise, rewrite the story to fully incorporate the critique.
        """,
        output_key="current_story",
        tools=[FunctionTool(exit_loop)],
    )
