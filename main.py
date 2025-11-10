import asyncio
import logging
from typing import Optional

from dotenv import load_dotenv
from google.adk.apps.app import App
from google.adk.events.event import Event
from google.adk.runners import InMemoryRunner

from workflows.story_refinement_loop import build_story_refinement_workflow


ADK_APP_NAME = "agents"  # Must match underlying ADK agent module path to avoid warnings.
STORY_AGENT_NAMES = {"InitialWriterAgent", "RefinerAgent"}


def _get_text_from_event(event: Event) -> Optional[str]:
    if not event.content or not event.content.parts:
        return None
    text = "".join(part.text or "" for part in event.content.parts if part.text)
    return text or None


def _extract_final_story(events: list[Event], root_agent_name: str) -> Optional[str]:
    """Return the final story text, first preferring the root agent response."""
    for event in reversed(events):
        if event.author != root_agent_name:
            continue
        if not event.is_final_response():
            continue
        if text := _get_text_from_event(event):
            return text

    latest_story: Optional[str] = None
    for event in events:
        if event.author not in STORY_AGENT_NAMES:
            continue
        if text := _get_text_from_event(event):
            latest_story = text
    return latest_story


async def main():
    load_dotenv()
    logging.getLogger("google_genai.types").setLevel(logging.ERROR)

    system = build_story_refinement_workflow()
    app = App(name=ADK_APP_NAME, root_agent=system)
    runner = InMemoryRunner(app=app)

    print("🚀 Running Story Refinement Loop...\n")

    story_prompt = "Escribe un articulo sobre Argentina como destino turistico."

    events = await runner.run_debug(
        story_prompt,
        user_id="local-user",
        session_id="story-session",
        quiet=True,
    )

    final_story = _extract_final_story(events, root_agent_name=system.name)

    print("\n===== FINAL STORY =====\n")
    if final_story:
        print(final_story)
    else:
        print("No se pudo obtener la historia final. Revisa los eventos en consola.")

    await runner.close()


if __name__ == "__main__":
    asyncio.run(main())
