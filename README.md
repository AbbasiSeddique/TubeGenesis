<div align="center">

# 🎬 TubeGenesis
### The AI-Native Autonomous Video Foundry

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org)
[![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vitejs.dev)
[![Celery](https://img.shields.io/badge/Celery-37814A?style=for-the-badge&logo=celery&logoColor=white)](https://docs.celeryq.dev)
[![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?&style=for-the-badge&logo=redis&logoColor=white)](https://redis.io)

*Transform simple text prompts into viral-ready YouTube content automatically.*

[Features](#-features) • [Architecture](#-architecture) • [Tech Stack](#-tech-stack) • [Getting Started](#-getting-started) • [Roadmap](#-roadmap)

</div>

---

## 🚀 Overview

**TubeGenesis** is a cutting-edge video automation platform engineered to revolutionize content creation. By orchestrating a symphony of Google's state-of-the-art AI tools (Gemini, Veo, Imagen, TTS), it automates the entire production pipeline—from conceptualization to final upload.

Whether you're scaling a Faceless Channel empire or generating marketing assets at speed, TubeGenesis handles the heavy lifting.

## ✨ Features

- **🧠 Deep Research & Scripting**: Utilizes **Gemini Pro** to research topics deeply and craft engaging, retention-optimized scripts (Hooks, Body, CTA).
- **🗣️ Hyper-Realistic Voiceovers**: Generates studio-quality narration using **Google Cloud TTS** and advanced audio post-processing.
- **🎥 AI Video Synthesis**: Creates stunning visuals using **Veo** or intelligently matches stock footage to script context.
- **⚡ Short-Form Optimization**: Automatically resizes and paces content for **YouTube Shorts** (9:16) and TikTok.
- **🔥 Dynamic Subtitles**: Generates and burns in word-by-word animated subtitles (karaoke style) for maximum engagement.
- **☁️ Auto-Pilot Uploads**: seamless integration with the **YouTube Data API** to upload, title, tag, and publish videos autonomously.
- **🛡️ Resilience & Scaling**: Built on an async microservices architecture (Celery + Redis) to handle massive concurrent workloads.

## 🏗️ Architecture

TubeGenesis follows a modern Event-Driven Architecture.

```mermaid
graph LR
    Client[React Client] -- REST --> API[FastAPI Gateway]
    API -- Push Job --> Redis[Redis Broker]
    Redis -- Pull Job --> Worker[Celery Worker Swarm]
    
    subgraph "AI Core"
        Worker -- Research --> Gemini
        Worker -- Visuals --> Veo
        Worker -- Audio --> TTS
    end
    
    Worker -- Upload --> YouTube
```

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (Async Python)
- **Task Queue**: Celery
- **Broker**: Redis
- **AI Orchestration**: Google Generative AI SDK (Gemini 1.5 Pro)
- **Video Processing**: MoviePy, FFmpeg
- **Image Generation**: Imagen 2 / 3

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: CSS Modules / Modern CSS
- **State**: React Hooks

### DevOps
- **Containerization**: Docker (planned)
- **Environment**: Python Virtualenv, Node.js

## ⚡ Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- Redis Server (running locally or via Docker)
- Google Cloud API Key (with Gemini & TTS access)

### Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/TubeGenesis.git
    cd TubeGenesis
    ```

2.  **Backend Setup**
    ```bash
    cd backend
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    
    pip install -r requirements.txt
    ```

3.  **Environment Configuration**
    Create a `.env` file in `backend/` or `youtube-automation/`:
    ```ini
    GOOGLE_API_KEY=your_gemini_api_key
    REDIS_URL=redis://localhost:6379/0
    USE_MOCK=false
    ```

4.  **Frontend Setup**
    ```bash
    cd ../frontend
    npm install
    ```

### Running the Platform

1.  **Start Redis** (Ensure it's running on port 6379)
2.  **Start Backend API**
    ```bash
    # In backend/
    uvicorn main:app --reload
    ```
3.  **Start Celery Worker**
    ```bash
    # In backend/
    celery -A app.worker.celery_app worker --loglevel=info -P solo
    ```
4.  **Start Frontend**
    ```bash
    # In frontend/
    npm run dev
    ```

Visit `http://localhost:5173` and start creating!

## 🗺️ Roadmap

- [ ] **Voice Cloning**: Integration with ElevenLabs for celebrity voice clones.
- [ ] **Multi-Platform**: Simultaneous upload to Instagram Reels and TikTok.
- [ ] **Trend Surfer**: Auto-detect trending topics on X/Google Trends and generate content.
- [ ] **SaaS Mode**: Multi-user support with Stripe integration.

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">
  <sub>Built with ❤️ by System Architect</sub>
</div>
