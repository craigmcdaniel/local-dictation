# Local Dictation

Independent home-lab integration of official OpenAI Whisper, not Wispr Flow or an official OpenAI server product.

## Quick start
Install Docker with Compose. Build with `docker compose build`. Download the official model using `docker compose run --rm --no-deps whisper python -c "import whisper; whisper.load_model('base.en', device='cpu', download_root='/models')"` after temporarily making the model mount writable, then restore the read-only mount. Alternatively run prepare-model.py in an environment with official openai-whisper==20250625 installed. Start with `docker compose up -d`. Open http://localhost:8765 and allow microphone access. Record, stop, copy transcript.

## API
GET /health; GET /v1/models; POST /v1/audio/transcriptions (multipart file, JSON text response; partial OpenAI API compatibility). Browser uses POST /speech with X-Local: 1. Localhost only; no authentication for trusted local users. Do not expose directly to a network. Audio is temporarily written to container storage and deleted after processing; Docker logging disabled. No claim of forensic erasure. No cloud transcription calls in application code. No global hotkey yet.

## Evidence (2026-12-25)
Container health and model endpoint verified; interactive dictation confirmed by operator. Idle container memory approximately 637 MiB. WSL host overhead measured separately; Docker later stopped during WSL troubleshooting. No GPU acceleration or formal accuracy benchmark. Dependencies are not fully hash-locked or audited.

## Sources
- https://github.com/openai/whisper (MIT code and weights)
- https://github.com/openai/whisper/blob/main/model-card.md
- https://pypi.org/project/openai-whisper/20250625/
- https://pytorch.org/ (CPU wheel index https://download.pytorch.org/whl/cpu)
- https://hub.docker.com/_/python
- https://ffmpeg.org/ (Debian package)
- https://github.com/pallets/flask
- https://github.com/Pylons/waitress

Model weights, recordings, logs, legacy implementation and local environments intentionally excluded from Git. Wrapper is independently authored.
