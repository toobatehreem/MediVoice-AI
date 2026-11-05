# MediVoice: Multimodal Medical AI Assistant

*A multimodal AI assistant that listens, sees and speaks.*

MediVoice is a voice-and-image assistant that acts like a doctor. You describe your symptoms out loud and upload a photo. The app writes down what you said, looks at the image with a vision model and answers in a spoken voice.

> ⚠️ **For learning purposes only.** This is not medical advice. Always see a qualified doctor.

## How it works

| Step | Module | Service |
|------|--------|---------|
| 🎤 Patient speaks → text | `voice_of_the_patient.py` | Groq Whisper (`whisper-large-v3`) |
| 🖼️ Image + question → diagnosis | `brain_of_the_doctor.py` | Groq vision LLM (Llama 4 Scout) |
| 🔊 Text → doctor's voice | `voice_of_the_doctor.py` | gTTS (or ElevenLabs) |
| 🖥️ Web UI | `gradio_app.py` | Gradio |

## Setup

1. **Install the system tools:**
   - [FFmpeg](https://ffmpeg.org/download.html), which must be on your `PATH`
   - PortAudio. You only need it to record from the terminal: `brew install portaudio` on macOS or `sudo apt install portaudio19-dev` on Linux. On Windows, `pip install PyAudio` includes it.

2. **Install the Python packages:**
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # macOS / Linux
   pip install -r requirements.txt
   ```

3. **Add your API keys:** copy `.env.example` to `.env` and fill in the keys.
   ```
   GROQ_API_KEY=...         # https://console.groq.com/keys
   ELEVENLABS_API_KEY=...   # optional, only needed for ElevenLabs voice
   ```

## Run

```bash
python gradio_app.py
```

Open the local URL it prints (usually http://127.0.0.1:7860). Record your question, upload an image (try `acne.jpg` or `dandruff.jpg`) and click **Submit**.

You can also run each module by itself to test one step, for example `python brain_of_the_doctor.py`.
