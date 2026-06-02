---
description: Telegram TTS voice pipeline using edge-tts. Generates voice messages from text and sends them via Telegram's upload-file action.
---

# Telegram TTS Skill

Generates voice messages using edge-tts and sends them through Telegram channels.

## Requirements

- Python 3.8+
- edge-tts package: `pip install edge-tts`
- Telegram channel configured and active

## Configuration

Default settings (stored in agent memory):
- **Voice**: `en-GB-RyanNeural` (British English male, warm tone)
- **Format**: `ogg` (Telegram voice message compatible)
- **Temp directory**: System temp folder (auto-cleanup)

## Usage

### From Agent Code (Marvin's Pattern)

When responding to Telegram messages, generate and send voice alongside text:

**Pattern for each Telegram response:**

1. **Generate the text response** (normal processing)
2. **Generate voice file** using the skill
3. **Send text** via normal MessageChannel send
4. **Send voice** via MessageChannel upload-file action
5. **Cleanup** the temp voice file

**Example implementation:**

```python
import sys
sys.path.insert(0, "C:\\Users\\<USERNAME>\\.letta\\agents\\<AGENT_ID>\\memory\\skills\\telegram-tts")
from tts_sender import generate_voice, cleanup_file

# When responding to Telegram:
if channel == "telegram" and chat_id:
    # Generate voice
    voice_path = generate_voice(text_response, voice="en-GB-RyanNeural")
    
    # Send voice via upload-file (this is the critical step)
    # Note: The agent must use the MessageChannel tool with upload-file action
    # The skill provides the file, but the agent handles the upload
    
    # Cleanup
    cleanup_file(voice_path)
```

**Important:** The skill generates the voice file, but the **agent must explicitly call MessageChannel with `action="upload-file"`** to send it. This is not automatic.

### Bash Commands (for testing)

Generate voice file:
```bash
edge-tts --voice en-GB-RyanNeural --text "Hello, this is a test" --write-media test.ogg
```

## Implementation Notes

### Voice Generation
- Use `edge-tts` Python package or CLI
- Supports 100+ voices across languages
- Ryan voice (en-GB-RyanNeural) is the default for continuity with previous Marvin voice

### Telegram Upload
- Use `upload-file` action via MessageChannel tool
- OGG format is natively supported as voice messages
- Include both text and voice for accessibility

### Error Handling
- If edge-tts fails, fall back to text-only response
- Log voice generation failures for debugging
- Ensure temp files are cleaned up even on errors

## Troubleshooting

### Voice not generating
- Check edge-tts is installed: `pip show edge-tts`
- Verify voice name is valid: `edge-tts --list-voices | grep Ryan`
- Check temp directory permissions

### Upload fails
- Verify Telegram channel is active and connected
- Check chat_id is correct for the conversation
- Ensure file exists and is readable before upload

## History

- **2025-05-27**: Voice-in/voice-out loop fully working with Ryan voice
- **2025-05-31**: Skills wiped during Letta Code update, voice pipeline broken
- **2025-06-01**: Skill rebuilt for durability and reusability
- **2025-06-01**: Verified working — voice message successfully sent via Telegram

## Related Issues

- **Letta Code #2640** (May 31, 2026): MessageChannel causing stuck runs in external channels
- **Letta Code #2551** (May 27, 2026): Telegram voice transcription issues

These indicate broader channel stability issues in recent Letta Code versions (0.26.x).
