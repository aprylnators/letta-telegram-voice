#!/usr/bin/env python3
"""
Send voice message to Telegram via Letta MessageChannel tool.
This script is called by the agent to send voice messages.
"""

import sys
import os

# Add skill path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tts_sender import generate_voice, cleanup_file

def main():
    if len(sys.argv) < 2:
        print("Usage: python send_voice.py <text> [voice]", file=sys.stderr)
        sys.exit(1)

    text = sys.argv[1]
    voice = sys.argv[2] if len(sys.argv) > 2 else "en-GB-RyanNeural"

    try:
        voice_path = generate_voice(text, voice)
        print(voice_path)  # Output path for the agent to use
    except Exception as e:
        print(f"Error generating voice: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
