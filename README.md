# AstorAI Voice Backend

A production-ready FastAPI backend for Voice-to-Text processing using Google Cloud Speech-to-Text.

## Features
- Handles audio uploads (.mp3, .wav, .m4a)
- Multi-language support (English, Hindi)
- Extensible provider pattern (ready for OpenAI Whisper)
- Async-first architecture

## Prerequisites
- Python 3.11+
- Google Cloud Service Account JSON key with Speech-to-Text API enabled.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Configuration**
   - Place your Google Cloud Service Account JSON file somewhere safe.
   - Create a `.env` file or export the variable directly:
     ```bash
     export GOOGLE_APPLICATION_CREDENTIALS="/absolute/path/to/your-key.json"
     ```

3. **Run the Server**
   ```bash
   uvicorn main:app --reload
   ```
   Server will start at `http://localhost:8000`.

## API Usage

### Health Check
`GET /health`

### Upload & Transcribe
`POST /api/voice/upload`

**Curl Example:**
```bash
curl -X POST "http://localhost:8000/api/voice/upload" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/test_audio.wav" \
  -F "language=en-US"
```

**Response:**
```json
{
  "success": true,
  "transcript": "Hello world this is a test.",
  "language": "en-US",
  "confidence": 0.98
}
```

## Architecture
- `app/api`: FastAPI route handlers.
- `app/services`: STT logic (Google STT impl).
- `app/utils`: File handling helpers.
- `app/config`: App configuration.
