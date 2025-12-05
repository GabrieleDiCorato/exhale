# Exhale - AI Stress Management & Anxiety Coach

> **⚠️ PROJECT STATUS: EDUCATIONAL / IN DEVELOPMENT**
>
> This project is an educational exploration of AI-powered mental health support tools. It is **not a replacement for professional mental health care** and should not be used in crisis situations.

A Retrieval-Augmented Generation (RAG) chatbot that provides stress management and anxiety support by combining evidence-based intervention retrieval with AI-powered guidance and emotional state monitoring.

## 📋 Context

This project is an **educational exploration of AI for mental health support**, demonstrating:

- **RAG (Retrieval-Augmented Generation)** for retrieving evidence-based coping strategies (CBT, mindfulness, breathing exercises)
- **Multi-agent orchestration** using Google's Agent Development Kit (ADK)
- **Emotional state monitoring** to detect anxiety levels and adjust response pacing
- **Crisis detection** with safety checks for self-harm or suicidal ideation
- **Intervention script retrieval** from curated mental health resources
- **Vector embeddings** for semantic matching of user distress to grounding techniques
- **Persistent session management** for tracking emotional patterns over time

## 🎯 Project Overview

Exhale supports users experiencing stress and anxiety by:

1. **Retrieving** evidence-based coping strategies and grounding techniques from curated mental health resources
2. **Monitoring** emotional state (calm/grounded, anxiety/panic, overwhelm/dissociation) using hybrid LLM + embedding analysis
3. **Guiding** users through interventions step-by-step with adaptive pacing based on distress level
4. **Detecting** crisis indicators (self-harm, suicidal ideation) and providing emergency resources
5. **Maintaining** conversation context to track emotional patterns and intervention effectiveness

## 🚨 Crisis Detection & Escalation

When a conversation shows **high anxiety (panic)** or **severe overwhelm**, Exhale can trigger alerts and provide emergency resources.

**Emotional State Monitoring:**
- **Frustration = Anxiety/Stress/Panic** (low/medium/high intensity)
- **Confusion = Overwhelm/Dissociation** (low/medium/high intensity)
- **Satisfaction = Calm/Grounded** (low/medium/high intensity)

**Crisis Alert Configuration:**
1. Enable alerts by setting `ESCALATION_ENABLED=true` in `.env`.
2. Provide `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` for crisis notifications.
3. Tune thresholds with `ESCALATION_DIMENSIONS` (frustration, confusion) and `ESCALATION_TRIGGER_LEVEL` (default: high).
4. Customize notifications via `ESCALATION_MESSAGE_TEMPLATE` and `ESCALATION_NOTICE_TEXT`.

**Safety Layer:**
The safety check agent performs crisis intervention screening. If the user mentions self-harm, suicide, or severe dissociation, the response is blocked and replaced with emergency contact information (988 in US, 112 in Europe).

## 🚀 Setup Guide

### Prerequisites

- **Python 3.11+**
- **UV** package manager (recommended) or pip
- **Google API Key** (for Gemini models)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/GabrieleDiCorato/exhale.git
   cd exhale
   ```

2. **Install dependencies**

   Using UV (recommended):
   ```bash
   uv sync --all-groups
   ```

3. **Configure environment variables**

   Copy the `.env.example` file to create your own `.env` file:
   ```bash
   cp .env.example .env
   ```

   Edit the `.env` file with your configuration. See `.env.example` for detailed documentation and examples of all available options.

4. **Prepare intervention resources**

   Place your mental health resource PDFs (CBT worksheets, mindfulness guides, breathing exercises) in the folder specified by `DOC_FOLDER_PATH` (e.g., `docs/`) and configure `DOC_WEB_URL_ROOT` to crawl mental health websites like mindful.org.

## 🔄 Loading the Intervention Scripts

**Before first run** or when you want to refresh the knowledge base with updated intervention resources:

```bash
uv run load-corpus
```

This command will:
- Clear the existing cache
- Reload all intervention PDFs from your document folder (CBT techniques, breathing exercises, grounding scripts)
- Crawl the configured mental health resource website (if `DOC_WEB_URL_ROOT` is set)
- Build new embeddings and save them to cache

The process may take several minutes depending on:
- Number of PDF files
- Website size and depth
- Your internet connection speed

**When to reload the corpus:**
- After adding new intervention scripts or mental health resources
- When curated websites have been updated
- If you change RAG configuration parameters (chunk size, overlap, etc.)
- To troubleshoot cache-related issues

## 🎮 Running the Application

### Using UV (Recommended)

The easiest way to launch Exhale is using the built-in uv script:

```bash
uv run exhale
```

This will:
- Initialize the intervention knowledge base
- Start the web server on port 42423
- Open the interface at `http://localhost:42423`

### Using ADK CLI Directly

Alternatively, you can use the ADK command directly:

```bash
adk web --port 42423 --session_service_uri sqlite+aiosqlite:///cache/exhale_sessions.db --logo-text Exhale
```

Navigate to the URL provided by the adk message.

## 🧩 Importing Exhale Programmatically

Importing the top-level `exhale` package intentionally has almost no side
effects.  When you need the ADK objects programmatically (e.g.
`from exhale import root_agent`), the package now lazy-loads
`exhale.agent` the moment one of those attributes is accessed.  This keeps
utility scripts such as `uv run load-corpus` lightweight while still exposing
the same public interface for ADK launchers.

## 📊 First Run

On first launch, the system will:
1. Check for existing cache in the `CACHE_DIR` folder
2. If no cache exists, automatically build the knowledge base:
   - Process PDF documents from `DOC_FOLDER_PATH`
   - Crawl website from `DOC_WEB_URL_ROOT` (if configured)
   - Generate embeddings and save to cache
3. Initialize the SQLite session database
4. Start the web server

**Note:** The initial knowledge base building may take several minutes if no cache exists. Subsequent starts will be fast, loading from the cached embeddings. Use `uv run load-corpus` to manually rebuild the cache when needed.


## 📝 Disclaimer

**CRITICAL: This is an educational project exploring AI applications in mental health support. It is NOT a substitute for professional mental health care.**

- **In Crisis?** Call emergency services immediately: **988** (US Suicide & Crisis Lifeline), **112** (Europe), or your local emergency number.
- **Need Professional Help?** Contact a licensed mental health professional, your doctor, or a crisis helpline.
- **Use at Your Own Risk:** This AI system cannot diagnose conditions, prescribe treatment, or handle mental health emergencies.

This project is for educational and research purposes. It is provided as-is with no warranties or guarantees of effectiveness or safety.
