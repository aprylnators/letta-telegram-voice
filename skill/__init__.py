"""
Telegram TTS Skill
Provides voice message generation and sending for Telegram channel responses.
"""

from .tts_sender import generate_voice, cleanup_file, DEFAULT_VOICE

__all__ = ["generate_voice", "cleanup_file", "DEFAULT_VOICE"]
