# Multimodal Knowledge Studio

A web platform where users upload documents, videos, images, and audio, and the system automatically:

- Extracts text (OCR, STT)
- Transcribes audio/video (Whisper)
- Detects objects/scenes in image/video (YOLOv8)
- Generates embeddings and stores them in a vector DB
- Enables semantic search
- Enables AI chat using RAG
- Supports voice input + speech output
- Provides admin dashboard, notifications, observability

## Features

- Upload documents, videos, images, and audio files
- Automatic transcription and OCR processing
- Object detection in images and videos
- Semantic search using vector embeddings
- AI-powered chat with RAG capabilities
- Voice input and speech output
- Admin dashboard with monitoring
- Notifications via Slack and Email
- Observability with Prometheus metrics

## How It Works

1. Users upload multimodal content through the web interface
2. System processes files in the background using specialized ML models
3. Content is indexed and stored in vector databases
4. Users can search semantically or chat with the AI using RAG
5. Results are displayed with citations and multimedia support

## Local Setup

```bash
docker compose up --build
```

Then visit http://localhost:3000

## AWS Deployment

See [AWS-DEPLOY.md](docs/AWS-DEPLOY.md) for deployment instructions.

## Screenshots

![Dashboard](docs/screenshots/dashboard.png)
![Upload](docs/screenshots/upload.png)
![Search](docs/screenshots/search.png)
![Chat](docs/screenshots/chat.png)