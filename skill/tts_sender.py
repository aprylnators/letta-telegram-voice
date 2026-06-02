"""
Telegram TTS Sender
Main entry point for sending voice messages via Telegram.
This module provides the high-level interface for text-to-voice conversion.
"""

import os
import sys
import tempfile
import subprocess
from pathlib import Path

# Configuration
DEFAULT_VOICE = "en-GB-RyanNeural"
VOICE_FORMAT = "ogg"


def generate_voice(text: str, voice: str = DEFAULT_VOICE) -> str:
    """
    Generate a voice file from text using edge-tts.

    Args:
        text: The text to convert to speech
        voice: The voice to use (default: Ryan)

    Returns:
        Path to the generated audio file
    """
    # Create temp file
    fd, temp_path = tempfile.mkstemp(suffix=f".{VOICE_FORMAT}")
    os.close(fd)

    # Run edge-tts
    cmd = [
        sys.executable, "-m", "edge_tts",
        "--voice", voice,
        "--text", text,
        "--write-media", temp_path
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        return temp_path
    except subprocess.CalledProcessError as e:
        # Clean up on failure
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise RuntimeError(f"edge-tts failed: {e.stderr}")
    except FileNotFoundError:
        # Clean up on failure
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise RuntimeError("edge-tts not found. Install with: pip install edge-tts")


def cleanup_file(file_path: str) -> None:
    """Safely remove a file."""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception:
        pass  # Best effort cleanup


if __name__ == "__main__":
    # Test mode
    test_text = "Hello, this is a test of the voice pipeline."
    try:
        voice_file = generate_voice(test_text)
        print(f"Generated: {voice_file}")
        print(f"File size: {os.path.getsize(voice_file)} bytes")
        cleanup_file(voice_file)
        print("Cleanup successful")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
