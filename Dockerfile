FROM python:3.12-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch==2.7.1
RUN pip install --no-cache-dir --index-url https://pypi.org/simple openai-whisper==20250625 flask==3.1.2 waitress==3.0.2
COPY server.py index.html ./
CMD ["python","-u","server.py"]
