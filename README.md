<div align="center">

# 🎙️ whisper-drop-in

**A 100% local, drop-in replacement for OpenAI's Audio API using FastAPI and Faster-Whisper.**

[![PyPI version](https://badge.fury.io/py/whisper-drop-in.svg)](https://badge.fury.io/py/whisper-drop-in)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![CI](https://github.com/varungor365/whisper-drop-in/actions/workflows/ci.yml/badge.svg)](https://github.com/varungor365/whisper-drop-in/actions)

<br/>

</div>

---

## ✨ Why this exists

If you're building voice apps or using AI agents that require transcription, OpenAI's Whisper API is great, but it costs money and requires an internet connection.

**whisper-drop-in** runs a local FastAPI server that perfectly mimics the `https://api.openai.com/v1/audio/transcriptions` endpoint. Just change your API base URL to `http://localhost:8000/v1` and you're done!

### Features
- ⚡ **Blazing Fast:** Uses `faster-whisper` (CTranslate2) which is up to 4x faster than standard Whisper.
- 🔌 **Drop-in Replacement:** Works out of the box with the official OpenAI Python and Node.js SDKs.
- 🔒 **100% Local:** No audio ever leaves your machine.

---

## 🚀 Quickstart

### Install
```bash
pip install whisper-drop-in
```

### Run the Server
```bash
whisper-server --model base --port 8000
```

### Use with OpenAI SDK

In Python:
```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-dummy", # Not needed for local!
    base_url="http://localhost:8000/v1"
)

with open("audio.mp3", "rb") as audio_file:
    transcription = client.audio.transcriptions.create(
        model="whisper-1", 
        file=audio_file
    )
    print(transcription.text)
```

---

## 🤖 AI Agent Context

See [CLAUDE.md](CLAUDE.md) for how AI coding agents should use this repository.

---

## 📄 License

MIT © Varun Ruhella. See [LICENSE](LICENSE) for details.

## Who this is for

Whisper Drop-In is for developers who want a local speech-to-text service with an OpenAI Audio API-compatible interface. It is useful for privacy-sensitive prototypes, offline transcription, local agents, and applications that should avoid sending audio to a hosted provider.

## Why star this repository

Star this project if local transcription, Faster-Whisper, FastAPI integration, or an OpenAI-compatible audio endpoint is useful in your stack.
