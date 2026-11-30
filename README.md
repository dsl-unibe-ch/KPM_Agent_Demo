# Task Running Agent Demo

This is a demostration of a **task-running agent** that uses GPUStack via an OpenAI-compatible API. The repository contains examples of two agents (`transcribe_agent`, `research_agent`) and a ToDO agent exercise (`parliamentary_agent`).

## Disclaimer
Browsing and scraping are subject to website T&Cs. Always read and respect `robots.txt`. Avoid too many requests at the same time.

## Warning!
Agents act autonomously using the tools and credentials you provide; review their prompts and tool permissions before running them.

## Prerequisites
1. IDE such as [VSCode](https://code.visualstudio.com)
2. Python 
   ```
   brew install uv
   uv python install 3.12
   ```
3. `ffmpeg`
   ```
   brew install ffmpeg
   ```
4. Create a GPUStack KEY [here](https://gpustack.unibe.ch/#/access-control/api-keys). Save it. 
5. Create a BRAVE Browser key [here](https://api-dashboard.search.brave.com/documentation/quickstart). Save it.

## How to run
1. Open this directory in your IDE (for example: VSCode).
2. In the IDE terminal create your virtual environment and environment file:

   ```bash
   uv venv --python 3.12
   source .venv/bin/activate
   uv pip install --python .venv/bin/python 'smolagents[openai]' python-dotenv requests markdownify yt-dlp
   cp .env.example .env
   ```
3. Fill in `.env` with your GPUStack API key and BRAVE Browser key

## Agents
An agent needs a description of the task and access to tools. 
In this repository, each agent file has two important parts - `ToolCallingAgent` and `agent.run()`. The `ToolCallingAgent` keeps track of all the tools and the agent configuration (such as the underlying model and maximum number of steps the agent can take). The tools themselves are described in `tools.py`. The function call `agent.run` contains the prompt describing the task which the agent must perform.

Reports and transcripts saved by the agents are written to `outputs/`, which is created automatically. Downloaded media remains in `downloads/`.

### Research Agent
The Research Agent browses the UniBE [Boris Portal](https://boris-portal.unibe.ch/home), selects projects and summarizes them. To run the agent, use

```
python research_agent.py
```

*What happens when you run the agent?*

*What steps follow?*

*Did it succeed? If not, What went wrong?*

DSpace Cris [Link](https://wiki.lyrasis.org/spaces/DSPACECRIS/overview)

### Transcribe Agent
The transcribe agent accepts a given URL from [SRF](https://www.srf.ch) and downloads and transcribes the first 45 secons of the video. To run the agent, use


```
python transcribe_agent.py
```

## To Do (Optional)
### Parliamentary Agent
**Objective:** Learn how to change the goal in `agent.run(...)` to experiment with different actions and pair with corresponding tools

**Task** You are running a parliament summarization agent that reads and summarizes motions filed. The motions are already pre-selected from [Curia_Vista](https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista) and saved in the folder `parliamentary_motions`. The agent should read the files from the folder `parliamentary_motions`, translate them to english and create a summary of each motion including the policy numbers, reporter name, submission date and status. A skeleton of the agent is present in the file `parliamentary_agent.py`. 

Fill out the missing `#TODO` sections. 

*Which tools does the agent need?*

*The `translate_to_english` and `save_output_as_markdown` tools are already implemented.*


**Note:** This sample deliberately offers only read-only access to a certain folder and saves reports in the `outputs/` folder, rather than offering unrestricted shell execution.

#### Solutions
The solutions are present in the files `parliamentary_agent_solved.py` and `tools_solved.py` for your reference

#### Parliament API Key
We used fixed data for this exercise for the parliamentary agent. However, 
the parliamentary data can also be accessed by creating an API key by following the [API Guidelines for access](https://ws.parl.ch/doc/api-guidelines.html) which is more suited for large scale data extraction that using a browser agent and automation. 