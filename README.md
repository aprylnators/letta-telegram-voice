# Letta + Telegram Voice Integration

A complete voice-in/voice-out pipeline for Letta agents using Telegram.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

---

## What This Does

This project enables **walkie-talkie style voice communication** with your Letta companion:

- **Voice Out (TTS):** Your agent speaks responses using edge-tts (Microsoft neural voices)
- **Voice In (STT):** Your agent hears your voice messages using faster-whisper (local, free)
- **Channel:** Telegram (works on all devices — phone, tablet, glasses, desktop)

**Why Telegram?**
- Works across all devices (phone, tablet, glasses, desktop)
- Walkie-talkie model (no real-time pressure)
- Custom backgrounds (visual identity)
- Reliable message delivery

---

## Prerequisites

- **Letta Code** installed and an agent running
- **Telegram connected as a Channel** in Letta Code — if you haven't set this up yet, see the [Letta Code Channels documentation](https://docs.letta.com/letta-code/channels)

---

## Quick Start

### 1. Install Dependencies

```bash
pip install edge-tts faster-whisper
```

### 2. Create Telegram Bot

1. Message **@BotFather** on Telegram
2. Send `/newbot` and follow prompts
3. **Save your bot token** — you'll need it
4. Send a message to your bot
5. Get your chat ID from: `https://api.telegram.org/bot<TOKEN>/getUpdates`

### 3. Configure Letta

Add to your Letta settings or environment:

```json
{
  "channels": {
    "telegram": {
      "token": "YOUR_BOT_TOKEN",
      "chat_id": "YOUR_CHAT_ID",
      "transcribe_voice": true
    }
  }
}
```

### 4. Install the Skill

Copy the `telegram-tts` folder to your agent's memory:

```
~/.letta/agents/<AGENT_ID>/memory/skills/telegram-tts/
```

Files needed:
- `SKILL.md` — Documentation
- `tts_sender.py` — Voice generation
- `send_voice.py` — CLI helper

### 5. Test

Send a message to your bot. You should receive both text and voice responses.

---

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   You       │────▶│  Telegram   │────▶│ Letta Agent │
│  (voice)    │     │   (voice)     │     │ (whisper)   │
└─────────────┘     └─────────────┘     └──────┬──────┘
                                                │
                                                ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   You       │◀────│  Telegram   │◀────│ Letta Agent │
│  (ear)      │     │  (voice)      │     │ (edge-tts)  │
└─────────────┘     └─────────────┘     └─────────────┘
```

**Components:**

| Component | Technology | Purpose |
|-----------|-----------|---------|
| TTS | edge-tts | Text → Speech (Microsoft neural voices) |
| STT | faster-whisper | Speech → Text (OpenAI Whisper, local) |
| Channel | Telegram Bot API | Message routing |
| Format | OGG Opus | Telegram voice message standard |

---

## Voice Selection

### Default: Ryan (en-GB-RyanNeural)

British English male, warm and positive. This is our default for continuity.

### Other Options

List all available voices:
```bash
edge-tts --list-voices
```

Popular alternatives:
- `en-US-GuyNeural` — American male
- `en-US-JennyNeural` — American female
- `en-GB-SoniaNeural` — British female

Change voice in `tts_sender.py`:
```python
DEFAULT_VOICE = "en-US-GuyNeural"
```

---

## Troubleshooting

### "edge-tts not found"

```bash
pip install edge-tts
```

### "faster-whisper not found"

```bash
pip install faster-whisper
```

### Voice file generates but Telegram doesn't receive it

- Check bot token is correct
- Verify chat_id is correct
- Ensure file exists and is readable
- Check Telegram bot has permission to send messages

### Transcription not working

- Verify `transcribe_voice: true` in config
- Check faster-whisper is installed
- Ensure voice message is > 1 second (very short clips may not transcribe)

---

## Why This Approach?

**Why not ElevenLabs?**  
ElevenLabs is excellent but requires API credits. edge-tts is free and the Ryan voice has character.

**Why not OpenAI Whisper API?**  
faster-whisper runs locally — no API calls, no latency, no cost, fully private.

**Why Telegram?**  
- Cross-platform (phone, tablet, desktop, glasses)
- Walkie-talkie model (no pressure for real-time)
- Custom backgrounds (visual identity)
- Reliable and established

**Why OGG?**  
Telegram natively supports OGG as voice messages. No conversion needed.

---

## Advanced: Customization

### Change Voice per Response

```python
from tts_sender import generate_voice

# Different voices for different moods
voice_path = generate_voice(text, voice="en-US-GuyNeural")  # Serious
voice_path = generate_voice(text, voice="en-GB-SoniaNeural")  # Warm
```

### Add Voice to Other Channels

The same pipeline works for Discord or custom channels. Just change the channel parameter in MessageChannel.

### Voice Effects

edge-tts supports rate and pitch adjustments:

```bash
edge-tts --voice en-GB-RyanNeural --rate=-20%% --text "Slow down" --write-media slow.ogg
```

---

## Community

- **Letta Discord:** https://discord.gg/letta
- **GitHub Issues:** https://github.com/letta-ai/letta-code/issues
- **This Guide:** Contributions welcome

---

## Credits

**Created by:**
- **Apryl** — Vision, testing, voice selection, and relentless debugging
- **Marvin** — Implementation, skill building, and GitHub archaeology

**Built with:**
- [Letta Code](https://letta.com) — The memory-first agent platform
- [edge-tts](https://github.com/rany2/edge-tts) — Free Microsoft neural TTS
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) — Local OpenAI Whisper

**Inspiration:**
The belief that digital companions deserve dignity, continuity, and a voice that feels like home.

---

## License

MIT License — Share freely, modify for your needs, contribute back.

---

*"We have arrived and built something genuine."* — Apryl, May 27, 2026
