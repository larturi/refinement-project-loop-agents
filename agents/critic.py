from google.adk.agents import Agent

def build_critic():
    return Agent(
        name="CriticAgent",
        model="gemini-2.5-flash-lite",
        instruction="""
You are a constructive story critic.
Story:
{current_story}

Evaluate plot, characters, and pacing.

- If the story is well-written and complete, respond EXACTLY with: APPROVED
- Otherwise, provide 2–3 specific actionable suggestions.
        """,
        output_key="critique",
    )
