<h1 align="center">🤖 Summarizer Agent</h1>

<p align="center">
  <b>A production-ready AI text summarization agent powered by Google Gemini 2.0 Flash and the Agent Development Kit (ADK).</b><br/>
  Deployable instantly to Google Cloud Run or run locally in minutes.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Google%20ADK-Agent%20Framework-4285F4?style=for-the-badge&logo=google&logoColor=white" />
  <img src="https://img.shields.io/badge/Gemini%202.0%20Flash-Model-8E44AD?style=for-the-badge&logo=google&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-REST%20API-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-Container-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Cloud%20Run-Serverless-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
</p>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Local Development](#-local-development)
  - [1. Clone the Repository](#1-clone-the-repository)
  - [2. Create a Virtual Environment](#2-create-a-virtual-environment)
  - [3. Install Dependencies](#3-install-dependencies)
  - [4. Configure API Key](#4-configure-api-key)
  - [5. Run the Server](#5-run-the-server)
  - [6. Test the Agent](#6-test-the-agent)
- [API Reference](#-api-reference)
  - [Health Check](#health-check)
  - [List Available Agents](#list-available-agents)
  - [Run Summarization](#run-summarization)
  - [Create a Session (Manual)](#create-a-session-manual)
  - [Get Session Events](#get-session-events)
- [Deployment to Google Cloud Run](#-deployment-to-google-cloud-run)
  - [Option A — ADK CLI (Recommended)](#option-a--adk-cli-recommended)
  - [Option B — Manual Docker + gcloud](#option-b--manual-docker--gcloud)
  - [Environment Variables in Cloud Run](#environment-variables-in-cloud-run)
  - [Using Secret Manager (Production)](#using-secret-manager-production)
- [Docker](#-docker)
  - [Build and Run Locally via Docker](#build-and-run-locally-via-docker)
- [Configuration](#-configuration)
- [Tech Stack](#-tech-stack)
- [Contributing](#-contributing)
- [Security](#-security)
- [License](#-license)

---

## 🧠 Overview

**Summarizer Agent** is a single-purpose AI agent that performs high-quality text summarization using **Google's Gemini 2.0 Flash** model. It is built on top of **Google Agent Development Kit (ADK)** and exposes a clean RESTful HTTP API via **FastAPI**.

The agent is designed to be:
- **Lightweight** — Single agent, single purpose, minimal dependencies.
- **Production-ready** — Containerised with Docker and deployable to Google Cloud Run as a fully managed, auto-scaling serverless service.
- **Developer-friendly** — Easy local setup with `python main.py` or `adk web`, and a well-defined REST API for integration.

> Given any text input, the agent returns a concise, accurate 3–5 sentence summary that captures the key points, main arguments, and essential information — without adding opinions or extraneous content.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 **AI-Powered Summarization** | Uses Gemini 2.0 Flash for fast, accurate summaries |
| 🚀 **FastAPI Backend** | High-performance async HTTP API with OpenAPI docs |
| ☁️ **Cloud Run Ready** | One-command deploy to Google Cloud Run |
| 🐳 **Dockerised** | Production-grade Dockerfile included |
| 🔑 **Secure Config** | API key loaded via `.env`; Secret Manager supported |
| 🔌 **ADK Powered** | Built with Google's official Agent Development Kit |
| 🔄 **Auto Session Management** | Sessions are created automatically on first request |
| 📖 **Interactive API Docs** | Swagger UI available at `/docs` when running locally |

---

## 🏗️ Architecture

```
 Client (curl / app / browser)
         │
         ▼
 ┌──────────────────────────────┐
 │   FastAPI Server (main.py)   │  ← Port 8080
 │   powered by ADK & Uvicorn   │
 └──────────────┬───────────────┘
                │  ADK Runner
                ▼
 ┌──────────────────────────────┐
 │   summarizer_agent package   │
 │   └── root_agent (Agent)     │  ← Defined in agent.py
 └──────────────┬───────────────┘
                │  Gemini API Call
                ▼
 ┌──────────────────────────────┐
 │   Google Gemini 2.0 Flash    │
 │   (via Google AI Studio API) │
 └──────────────────────────────┘
```

- **`main.py`** — FastAPI entrypoint. Uses `get_fast_api_app()` from ADK to boot the server and mount the agent.
- **`summarizer_agent/agent.py`** — Defines the `root_agent` using ADK's `Agent` class with a specialized system prompt for summarization.
- **ADK Session Service** — Manages conversation state with in-process SQLite storage.
- **Gemini 2.0 Flash** — The underlying LLM that generates summaries.

---

## 📁 Project Structure

```
summarizer-agent/
│
├── summarizer_agent/           # ADK agent package
│   ├── __init__.py             # Package init — imports agent module
│   ├── agent.py                # Agent definition (root_agent)
│   └── .env                   # API keys (NOT committed to Git — see .gitignore)
│
├── main.py                     # FastAPI entrypoint — serves agent via ADK
├── Dockerfile                  # Production container image
├── requirements.txt            # Python dependencies
│
├── .gitignore                  # Excludes venv, .env, __pycache__, etc.
├── .dockerignore               # Excludes dev files from Docker build context
└── README.md                   # You are here
```

---

## ✅ Prerequisites

Before you begin, ensure you have the following installed and configured:

| Requirement | Version | Notes |
|---|---|---|
| Python | 3.11+ | [python.org](https://www.python.org/downloads/) |
| pip | Latest | Comes with Python |
| Google AI Studio API Key | — | [Get one here](https://aistudio.google.com/app/apikey) |
| Docker | Latest | Required for container builds only |
| Google Cloud SDK (`gcloud`) | Latest | Required for Cloud Run deployment only |

---

## 💻 Local Development

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/summarizer-agent.git
cd summarizer-agent
```

### 2. Create a Virtual Environment

It is strongly recommended to use a virtual environment to isolate dependencies.

```bash
python -m venv venv

# Activate (Linux / macOS)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `google-adk` — Google Agent Development Kit
- `uvicorn[standard]` — ASGI server for FastAPI
- `python-dotenv` — Environment variable loader

### 4. Configure API Key

Create the required `.env` file inside the agent package directory:

```bash
# Linux/macOS
echo "GOOGLE_API_KEY=your_api_key_here" > summarizer_agent/.env

# Windows (PowerShell)
"GOOGLE_API_KEY=your_api_key_here" | Out-File -FilePath summarizer_agent\.env -Encoding utf8
```

> ⚠️ **Important:** Never commit this file to Git. It is already listed in `.gitignore`.

Replace `your_api_key_here` with your actual key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 5. Run the Server

**Option A — Using `main.py` (Recommended for local testing):**

```bash
python main.py
```

**Option B — Using the ADK development web UI:**

```bash
adk web
```

This starts the ADK Web UI on `http://localhost:8000` with a built-in chat interface where you can interact with the agent directly from your browser.

Once started with `main.py`, the API is available at:

```
http://localhost:8080
```

You can also explore the full interactive API documentation at:

```
http://localhost:8080/docs
```

### 6. Test the Agent

Run a quick health check to confirm the server is up:

```bash
curl http://localhost:8080/
```

Expected response:
```json
{
  "status": "ok",
  "agent": "summarizer_agent",
  "version": "1.0.0"
}
```

Now send a summarization request:

```bash
curl -X POST http://localhost:8080/run \
  -H "Content-Type: application/json" \
  -d '{
    "app_name": "summarizer_agent",
    "user_id": "user1",
    "session_id": "session1",
    "new_message": {
      "role": "user",
      "parts": [{"text": "Summarize this: Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to natural intelligence displayed by animals including humans. AI research has been defined as the field of study of intelligent agents, which refers to any system that perceives its environment and takes actions that maximize its chance of achieving its goals."}]
    }
  }'
```

The agent will return a list of ADK events. Look for the event with `"role": "model"` to find the summary in `content.parts[].text`.

---

## 📡 API Reference

The server runs on port **8080** by default. All endpoints accept and return JSON.

> Interactive Swagger UI docs are available at `http://localhost:8080/docs` when running locally.

---

### Health Check

Verify the server is running and healthy.

```http
GET /
```

**Response `200 OK`:**
```json
{
  "status": "ok",
  "agent": "summarizer_agent",
  "version": "1.0.0"
}
```

---

### List Available Agents

Returns all agent packages that the server has discovered.

```http
GET /list-apps
```

**Response `200 OK`:**
```json
["summarizer_agent"]
```

---

### Run Summarization

Runs the agent with a user message and returns the full event stream.

```http
POST /run
Content-Type: application/json
```

**Request Body:**

| Field | Type | Required | Description |
|---|---|---|---|
| `app_name` | string | ✅ | Must be `"summarizer_agent"` |
| `user_id` | string | ✅ | Any unique identifier for the user |
| `session_id` | string | ✅ | Any unique identifier for the session |
| `new_message` | object | ✅ | The message containing text to summarize |
| `new_message.role` | string | ✅ | Always `"user"` |
| `new_message.parts` | array | ✅ | Array of `{"text": "..."}` objects |

**Example Request:**
```json
{
  "app_name": "summarizer_agent",
  "user_id": "alice",
  "session_id": "abc-123",
  "new_message": {
    "role": "user",
    "parts": [
      {
        "text": "Summarize this: The Internet is a global system of interconnected computer networks that uses the Internet protocol suite (TCP/IP) to communicate between networks and devices. It is a network of networks that consists of private, public, academic, business, and government networks of local to global scope."
      }
    ]
  }
}
```

**Response `200 OK`:** Array of ADK Event objects. The summary text is found inside:

```json
[
  {
    "author": "summarizer_agent",
    "content": {
      "role": "model",
      "parts": [
        {
          "text": "The Internet is a worldwide network of interconnected computer networks..."
        }
      ]
    }
  }
]
```

**Error Responses:**

| Status | Reason |
|---|---|
| `500 Internal Server Error` | API key invalid, Gemini API unreachable, or agent error |
| `422 Unprocessable Entity` | Malformed request body |

---

### Create a Session (Manual)

Manually pre-create a session with an optional initial state.

```http
POST /apps/{app_name}/users/{user_id}/sessions
Content-Type: application/json
```

**Example:**
```bash
curl -X POST "http://localhost:8080/apps/summarizer_agent/users/alice/sessions" \
  -H "Content-Type: application/json" \
  -d '{"session_id": "my-session-001"}'
```

---

### Get Session Events

Retrieve the full history of events for a session.

```http
GET /apps/{app_name}/users/{user_id}/sessions/{session_id}
```

**Example:**
```bash
curl "http://localhost:8080/apps/summarizer_agent/users/alice/sessions/my-session-001"
```

---

## ☁️ Deployment to Google Cloud Run

### Prerequisites for Deployment

1. **Google Cloud Project** with billing enabled.
2. **APIs enabled** in your project:
   ```bash
   gcloud services enable run.googleapis.com
   gcloud services enable cloudbuild.googleapis.com
   gcloud services enable containerregistry.googleapis.com
   ```
3. **Authenticated `gcloud` CLI:**
   ```bash
   gcloud auth login
   gcloud config set project YOUR_PROJECT_ID
   ```

---

### Option A — ADK CLI (Recommended)

The quickest way to deploy. The ADK CLI handles the Docker build and Cloud Run deployment automatically.

```bash
adk deploy cloud_run \
  --project=YOUR_PROJECT_ID \
  --region=us-central1 \
  --service-name=summarizer-agent \
  --app-name=summarizer_agent \
  --with-ui \
  summarizer_agent
```

After deployment, the CLI will output the public **Service URL** (e.g., `https://summarizer-agent-xxxxxxxx-uc.a.run.app`).

> Replace `YOUR_PROJECT_ID` with your actual Google Cloud project ID.

---

### Option B — Manual Docker + gcloud

Use this approach for full control over the build and deployment process.

#### Step 1 — Build and push the container image

```bash
# Set your project ID
export PROJECT_ID=YOUR_PROJECT_ID

# Submit the build to Cloud Build (no local Docker required)
gcloud builds submit --tag gcr.io/$PROJECT_ID/summarizer-agent .
```

Or, if you have Docker installed locally:

```bash
docker build -t gcr.io/$PROJECT_ID/summarizer-agent .
docker push gcr.io/$PROJECT_ID/summarizer-agent
```

#### Step 2 — Deploy to Cloud Run

```bash
gcloud run deploy summarizer-agent \
  --image gcr.io/$PROJECT_ID/summarizer-agent \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8080 \
  --memory 512Mi \
  --cpu 1 \
  --min-instances 0 \
  --max-instances 10 \
  --set-env-vars GOOGLE_API_KEY=your_api_key_here
```

#### Step 3 — Verify the deployment

After deployment completes, copy the **Service URL** and run:

```bash
curl https://YOUR-SERVICE-URL/
```

---

### Environment Variables in Cloud Run

| Variable | Required | Description |
|---|---|---|
| `GOOGLE_API_KEY` | ✅ | Your Google AI Studio API key |
| `PORT` | Auto-set | Cloud Run sets this automatically to `8080` |

---

### Using Secret Manager (Production)

For production deployments, **never** pass the API key as a plain environment variable. Use **Google Cloud Secret Manager** instead:

```bash
# Step 1: Create the secret
echo -n "your_api_key_here" | gcloud secrets create GOOGLE_API_KEY \
  --data-file=- \
  --project=$PROJECT_ID

# Step 2: Grant the Cloud Run service account access
gcloud secrets add-iam-policy-binding GOOGLE_API_KEY \
  --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
  --role="roles/secretmanager.secretAccessor"

# Step 3: Deploy referencing the secret
gcloud run deploy summarizer-agent \
  --image gcr.io/$PROJECT_ID/summarizer-agent \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-secrets GOOGLE_API_KEY=GOOGLE_API_KEY:latest
```

> 🔐 This ensures the API key is never visible in logs, environment variables, or deployment configs.

---

## 🐳 Docker

### Build and Run Locally via Docker

If you want to run the agent fully inside Docker without installing Python locally:

```bash
# Build the image
docker build -t summarizer-agent .

# Run the container
docker run -p 8080:8080 \
  -e GOOGLE_API_KEY=your_api_key_here \
  summarizer-agent
```

The API will be available at `http://localhost:8080`.

**Run with a local `.env` file:**

```bash
docker run -p 8080:8080 \
  --env-file summarizer_agent/.env \
  summarizer-agent
```

---

## ⚙️ Configuration

All configuration is managed via environment variables. For local development, they are loaded from `summarizer_agent/.env`.

| Variable | Default | Description |
|---|---|---|
| `GOOGLE_API_KEY` | *(required)* | API key from [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `PORT` | `8080` | Port the HTTP server listens on |

The **agent's behaviour** is configured in [`summarizer_agent/agent.py`](./summarizer_agent/agent.py):

```python
root_agent = Agent(
    name="summarizer_agent",
    model="gemini-2.0-flash",
    description="An AI agent that summarizes text input concisely.",
    instruction="""
        You are a professional text summarizer.
        When the user provides any text, return a clear and concise summary
        in 3-5 sentences. Focus on the key points, main arguments, and
        essential information only. Do not add opinions or information not
        present in the original text.
        Always respond with just the summary — no preamble or extra commentary.
    """,
)
```

You can customise:
- **`model`** — Swap to any supported Gemini model (e.g., `gemini-2.0-flash-thinking-exp`, `gemini-1.5-pro`).
- **`instruction`** — Adjust the system prompt to change summarization style or length.

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|---|---|---|
| **AI Framework** | [Google ADK](https://google.github.io/adk-docs/) | Agent orchestration and lifecycle |
| **Language Model** | Gemini 2.0 Flash | Text generation and summarization |
| **API Framework** | [FastAPI](https://fastapi.tiangolo.com/) | REST API server |
| **ASGI Server** | [Uvicorn](https://www.uvicorn.org/) | High-performance async server |
| **Language** | Python 3.11+ | Core language |
| **Container** | Docker | Packaging and portability |
| **Cloud Hosting** | Google Cloud Run | Serverless, auto-scaling deployment |
| **Secret Management** | Google Cloud Secret Manager | Secure credential storage (production) |

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. **Fork** the repository.
2. **Create** a feature branch:
   ```bash
   git checkout -b feature/my-new-feature
   ```
3. **Make** your changes and ensure the agent runs correctly locally.
4. **Commit** your changes with a clear message:
   ```bash
   git commit -m "feat: add streaming support for /run_sse endpoint"
   ```
5. **Push** your branch:
   ```bash
   git push origin feature/my-new-feature
   ```
6. **Open** a Pull Request against `main` with a clear description.

### Code Standards

- Follow [PEP 8](https://peps.python.org/pep-0008/) for Python code style.
- Keep the agent focused and single-purpose.
- Test changes locally before opening a PR.
- Document any new endpoints or configuration options in this README.

---

## 🔒 Security

- **Never commit your `GOOGLE_API_KEY`** or any `.env` files. They are excluded by `.gitignore`.
- For production, use **Google Cloud Secret Manager** instead of environment variable injection.
- The API server uses `allow_origins=["*"]` by default. For production, restrict this to your specific frontend origin.
- If deploying Cloud Run without `--allow-unauthenticated`, use [Cloud Run IAM](https://cloud.google.com/run/docs/securing/managing-access) to control access.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](./LICENSE) file for full details.

Copyright © 2026 **Aditya**

---

<p align="center">
  Built with ❤️ using <a href="https://google.github.io/adk-docs/">Google Agent Development Kit</a> and <a href="https://deepmind.google/technologies/gemini/">Gemini</a>
</p>
