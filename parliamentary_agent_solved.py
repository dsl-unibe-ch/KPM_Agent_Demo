

from smolagents import ToolCallingAgent
from tools_solved import save_output_as_markdown, list_files, read_file, translate_to_english, model

agent = ToolCallingAgent(
    tools=[
        save_output_as_markdown,
        list_files,
        read_file,
        translate_to_english,
    ],
    model=model,
    max_steps=20,
)


agent.run("""

You are a parliamentary agent.

Read the available parliamentary motions by
using list_files with folder="parliamentary_motions".

For each returned file, use read_file with:
- folder="parliamentary_motions"
- filename set to the returned filename

Provide a summary of each motion including the key details.
Include the policy numbers, reporter name, submission date and status.

Save the report using save_output_as_markdown with
filename="parliamentary_report_2026.md".
""")