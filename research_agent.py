"""A tiny, task-driven agent using GPUStack and three Python tools."""

from smolagents import ToolCallingAgent
from smolagents import ApiWebSearchTool, VisitWebpageTool
from tools import (BRAVE_API_KEY, 
    save_output_as_markdown, model,   
)

agent = ToolCallingAgent(
    tools=[
        save_output_as_markdown,
        ApiWebSearchTool(
            api_key=BRAVE_API_KEY
        ),
        VisitWebpageTool(max_output_length=5000),
    ],
    model=model,
    max_steps=30,
)
agent.run(
    """
    Visit https://boris-portal.unibe.ch/search?configuration=project

    Identify 2 research projects

    Read their project pages.
    Compare their titles, objectives and methodologies and principal investigator
    Save the comparison as a Markdown report called research_summary.md
    using save_output_as_markdown.

    Include source URLs.
    """
)

