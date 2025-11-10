from google.adk.agents import SequentialAgent, LoopAgent

from agents.initial_writer import build_initial_writer
from agents.critic import build_critic
from agents.refiner import build_refiner

def build_story_refinement_workflow():
    initial_writer = build_initial_writer()
    critic = build_critic()
    refiner = build_refiner()

    refinement_loop = LoopAgent(
        name="StoryRefinementLoop",
        sub_agents=[critic, refiner],
        max_iterations=3   # lo ajustás según preferencia
    )

    root = SequentialAgent(
        name="StoryPipeline",
        sub_agents=[initial_writer, refinement_loop],
    )

    return root
