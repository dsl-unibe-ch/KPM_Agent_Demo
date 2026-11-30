from smolagents import OpenAIServerModel, Path, load_dotenv, tool
import os
import subprocess
import sys
from openai import OpenAI
    
ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")
OUTPUT = ROOT / "downloads"
REPORT_OUTPUT = ROOT / "outputs"
READABLE_FOLDERS = {
    "parliamentary_motions": ROOT / "parliamentary_motions",
}

GPUSTACK_MODEL = os.environ["GPUSTACK_MODEL"]
GPUSTACK_URL = os.environ["GPUSTACK_URL"].rstrip("/") + "/v1"
GPUSTACK_API_KEY = os.environ["GPUSTACK_API_KEY"]
BRAVE_API_KEY = os.environ["BRAVE_API_KEY"]
GPUSTACK_WHISPER_MODEL = os.environ["GPUSTACK_WHISPER_MODEL"]


model = OpenAIServerModel(
    model_id=GPUSTACK_MODEL,
    api_base=GPUSTACK_URL,
    api_key=GPUSTACK_API_KEY,
)


@tool
def save_output_as_markdown(content: str, filename: str = "output.md") -> str:
    """Save the task output as a Markdown file in the outputs folder.

    Args:
        content: The full Markdown report, with filenames as evidence.
        filename: The name of the Markdown file, without a folder path.
    """
    print("[TOOL] save_output_as_markdown")
    if not filename or filename in {".", ".."} or Path(filename).name != filename:
        raise ValueError("filename must be a file name without a folder path")
    REPORT_OUTPUT.mkdir(exist_ok=True)
    destination = REPORT_OUTPUT / filename
    destination.write_text(content, encoding="utf-8")
    return f"Saved to {destination}"


@tool
def download_srf_video(url: str) -> str:
    """Download the first 45 seconds of an SRF on-demand video.

    Args:
        url: Public SRF Play video URL.
    """
    print(f"[TOOL] Downloading video: {url}")

    if not url.startswith("https://www.srf.ch/play/tv/"):
        return "Error: Expected an SRF Play URL."

    if "/live/" in url:
        return "Error: Use an on-demand video, not live TV."

    # Avoid accidentally using a previous download
    for old in OUTPUT.glob("srf_clip.*"):
        old.unlink()

    try:
        subprocess.run(
            [
                sys.executable, "-m", "yt_dlp",
                "--no-playlist",
                "--download-sections", "*00:00:00-00:00:45",
                "-f", "HLS-H264-HD-331",
                "-o", str(OUTPUT / "srf_clip.%(ext)s"),
                url,
            ],
            check=True,
            timeout=180,
        )
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
        raise RuntimeError(f"Video download failed: {e}") from e

    videos = [
        p for p in OUTPUT.glob("srf_clip.*")
        if p.suffix.lower() in {".mp4", ".mkv", ".webm", ".ts"}
    ]

    if not videos:
        return "Error: No video downloaded."

    return str(videos[0])


@tool
def transcribe_audio(video_path: str) -> str:
    """Extract audio from a downloaded video and transcribe with GPUStack Whisper.

    Args:
        video_path: Path returned by download_srf_video.
    """
    print(f"[TOOL] Transcribing: {video_path}")

    video = Path(video_path).resolve()

    if video.parent != OUTPUT.resolve() or not video.is_file():
        return "Error: Video file not found in downloads."

    audio = OUTPUT / "audio.mp3"

    # Extract lightweight mono audio
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(video),
            "-vn", "-ac", "1", "-ar", "16000",
            "-b:a", "48k",
            str(audio),
        ],
        check=True,
        timeout=60,
    )

    client = OpenAI(
        base_url=GPUSTACK_URL,
        api_key=GPUSTACK_API_KEY,
        timeout=120,
    )

    with audio.open("rb") as f:
        result = client.audio.transcriptions.create(
            model=GPUSTACK_WHISPER_MODEL,
            file=f,
            language="de",
        )

    return result.text


@tool
def translate_to_english(content: str) -> str:
    """Translate the given content to English.

    Args:
        content: The text to translate.
    """
    print("[TOOL] translate_to_english")
    client = OpenAI(
        api_key=GPUSTACK_API_KEY,
        base_url=GPUSTACK_URL,
    )
    response = client.chat.completions.create(
        model=GPUSTACK_MODEL,
        messages=[
            {
                "role": "user",
                "content": f"Translate the following text to English:\n\n{content}"
            }
        ]
    )
    translation = response.choices[0].message.content
    return f"Translated to English: {translation}"

def get_readable_folder(folder: str) -> Path:
    if folder not in READABLE_FOLDERS:
        raise ValueError(f"Folder is not allowed: {folder}")
    return READABLE_FOLDERS[folder]

@tool
def list_files(folder: str) -> str:
    """List text files in an allowed folder.

    Args:
        folder: Workspace-relative folder containing the files.
    """
    print(f"[TOOL] list_files({folder})")
    source = get_readable_folder(folder)
    return "\n".join(sorted(path.name for path in source.glob("*.txt")))

@tool
def read_file(folder: str, filename: str) -> str:
    """Read a text file from an allowed folder.

    Args:
        folder: Workspace-relative folder containing the file.
        filename: Name of the text file to read.
    """
    print(f"[TOOL] read_file({folder}, {filename})")
    source = get_readable_folder(folder)
    if filename not in {path.name for path in source.glob("*.txt")}:
        return "Error: Unknown filename"
    return (source / filename).read_text(encoding="utf-8")

