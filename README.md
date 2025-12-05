# Exhale - AI Stress Management & Anxiety Coach

> **⚠️ PROJECT STATUS: EDUCATIONAL / IN DEVELOPMENT**
>
> This is an educational exploration of AI-powered mental health support tools. It is **not a replacement for professional mental health care** and should not be used in crisis situations. This proof-of-concept runs locally with no production security features.

A Retrieval-Augmented Generation (RAG) chatbot for stress management and anxiety support, combining evidence-based intervention retrieval with AI-powered guidance and emotional state monitoring.

## 📋 Context

This project demonstrates AI techniques for mental health support:

- **RAG (Retrieval-Augmented Generation)** – retrieves evidence-based coping strategies from curated resources
- **Multi-agent orchestration** – uses Google's Agent Development Kit (ADK) for workflow management
- **Emotional state monitoring** – detects anxiety levels and adjusts response pacing
- **Crisis detection** – performs safety checks for self-harm or suicidal ideation
- **Vector embeddings** – semantically matches user distress to appropriate interventions
- **Session persistence** – tracks emotional patterns over time

## 🎯 How It Works

Exhale supports users experiencing stress and anxiety through:

1. **Retrieval** – finds evidence-based coping strategies from curated mental health resources
2. **Monitoring** – analyzes emotional state (calm/anxiety/overwhelm) using hybrid LLM + embedding analysis
3. **Guidance** – delivers interventions step-by-step with adaptive pacing based on distress level
4. **Crisis detection** – identifies self-harm or extreme emotional states. Provides emergency resources and triggers human escalation
5. **Context tracking** – maintains conversation history to monitor emotional patterns and intervention effectiveness

## 🚨 Crisis Detection & Escalation

Exhale monitors conversations for **high anxiety (panic)** or **severe overwhelm** and can trigger alerts with emergency resources.

**Emotional State Dimensions:**
- **Frustration** – Anxiety/Stress/Panic (low/medium/high)
- **Confusion** – Overwhelm/Dissociation (low/medium/high)
- **Satisfaction** – Calm/Grounded (low/medium/high)

**Crisis Alert Configuration:**
1. Set `ESCALATION_ENABLED=true` in `.env`
2. Provide `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` for notifications
3. Configure thresholds: `ESCALATION_DIMENSIONS` and `ESCALATION_TRIGGER_LEVEL`
4. Customize messages: `ESCALATION_MESSAGE_TEMPLATE` and `ESCALATION_NOTICE_TEXT`

**Safety Layer:**
The safety check agent screens for crisis indicators. If self-harm or severe dissociation is detected, the response is blocked and replaced with emergency contacts (988 in US, 112 in Europe).

## 🚀 Setup Guide

### Prerequisites

- **Python 3.12+**
- **UV** package manager (recommended) or pip
- **Google API Key** (for Gemini models)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/GabrieleDiCorato/exhale.git
   cd exhale
   ```

2. **Install dependencies with UV**
   ```bash
   uv sync --all-groups
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your configuration (see `.env.example` for documentation).

4. **Prepare resources**
   - Place mental health PDFs in `DOC_FOLDER_PATH` (default: `docs/`)
   - Configure `DOC_WEB_URL_ROOT` to crawl additional websites (e.g., mindful.org)

## 🔄 Loading the Knowledge Base

Run this command before first use or when refreshing intervention resources:

```bash
uv run load-corpus
```

This command:
- Clears existing cache
- Processes all PDFs from `DOC_FOLDER_PATH`
- Crawls websites from `DOC_WEB_URL_ROOT` (if configured)
- Generates and caches embeddings

**Processing time** depends on the number of documents, website size, and internet speed.

**Reload when:**
- Adding new intervention resources
- Updating curated websites
- Changing RAG configuration (chunk size, overlap, etc.)
- Troubleshooting cache issues

## 🎮 Running the Application

### Using UV (Recommended)

```bash
uv run exhale
```

This initializes the knowledge base, starts the web server on port 42423, and opens `http://localhost:42423`.

### Using ADK CLI Directly

```bash
adk web --port 42423 --session_service_uri sqlite+aiosqlite:///cache/exhale_sessions.db --logo-text Exhale
```

Navigate to the URL shown in the terminal.

## 🧩 Programmatic Usage

The `exhale` package uses lazy loading for minimal side effects. ADK objects (e.g., `from exhale import root_agent`) are loaded only when accessed, keeping utility scripts like `uv run load-corpus` lightweight while maintaining the full API for ADK launchers.

## 📊 First Run

On first launch:
1. Checks for cached embeddings in `CACHE_DIR`
2. If no cache exists, automatically builds the knowledge base:
   - Processes PDFs from `DOC_FOLDER_PATH`
   - Crawls `DOC_WEB_URL_ROOT` (if configured)
   - Generates and caches embeddings
3. Initializes SQLite session database
4. Starts the web server

**Note:** Initial knowledge base building may take several minutes. Subsequent starts load instantly from cache. Use `uv run load-corpus` to rebuild manually.


## 📝 Disclaimer

**⚠️ CRITICAL: This is an educational project. It is NOT a substitute for professional mental health care.**

- **In Crisis?** Call emergency services immediately: **988** (US), **112** (Europe), or your local emergency number
- **Need Help?** Contact a licensed mental health professional, your doctor, or a crisis helpline
- **Limitations:** This system cannot diagnose conditions, prescribe treatment, or handle emergencies

Provided as-is for educational purposes with no warranties or guarantees of effectiveness or safety.
