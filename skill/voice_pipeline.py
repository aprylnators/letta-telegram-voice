"""
Telegram TTS Voice Pipeline
Generates voice messages using edge-tts and sends via Telegram upload-file action.
"""

import asyncio
import os
import tempfile
import subprocess
from pathlib import Path
from typing import Optional

# Default configuration
DEFAULT_VOICE = "en-GB-RyanNeural"
DEFAULT_FORMAT = "ogg"


async def generate_voice_file(
    text: str,
    voice: str = DEFAULT_VOICE,
    output_path: Optional[str] = None
) -> str:
    """
    Generate voice file using edge-tts.

    Args:
        text: Text to convert to speech
        voice: Voice to use (default: en-GB-RyanNeural)
        output_path: Optional specific output path, otherwise uses temp file

    Returns:
        Path to generated audio file
    """
    if not output_path:
        # Create temp file with .ogg extension
        fd, output_path = tempfile.mkstemp(suffix=".ogg")
        os.close(fd)

    # Build edge-tts command
    cmd = [
        "edge-tts",
        "--voice", voice,
        "--text", text,
        "--write-media", output_path
    ]

    # Run edge-tts
    try:
        result = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await result.communicate()

        if result.returncode != 0:
            raise RuntimeError(f"edge-tts failed: {stderr.decode()}")

        return output_path

    except FileNotFoundError:
        raise RuntimeError("edge-tts not found. Install with: pip install edge-tts")


def cleanup_voice_file(file_path: str) -> None:
    """Safely remove temporary voice file."""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        # Log but don't fail if cleanup fails
        print(f"Warning: Failed to cleanup voice file {file_path}: {e}")


# For use as a skill - the agent can call these functions directly
__all__ = ["generate_voice_file", "cleanup_voice_file", "DEFAULT_VOICE", "DEFAULT_FORMAT"]
