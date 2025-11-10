from google.adk.agents import Agent

def build_initial_writer():
    return Agent(
        name="InitialWriterAgent",
        model="gemini-2.5-flash-lite",
        instruction="""
Write the first draft of a short story (100–150 words) based strictly on the user's prompt.
Output ONLY the story text.
        """,
        output_key="current_story",
    )
