

from smolagents import ToolCallingAgent
from tools import OUTPUT, save_output_as_markdown, download_srf_video, transcribe_audio, model

OUTPUT.mkdir(exist_ok=True)


agent = ToolCallingAgent(
    tools=[
        save_output_as_markdown,
        download_srf_video,
        transcribe_audio,
    ],
    model=model,
    max_steps=10,
)


agent.run("""
Download the first 45 seconds of this SRF video:

https://www.srf.ch/play/tv/-/video/-?urn=urn%3Asrf%3Avideo%3Aa67de540-5b26-4c52-b5fa-5a65925ac894

Then transcribe it using GPUStack Whisper by calling transcribe_audio with
the video path returned by download_srf_video.

Do not search for alternative URLs or browse webpages.

Save the resulting transcript using save_output_as_markdown with
filename="transcript.md".
""")