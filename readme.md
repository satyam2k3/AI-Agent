# 💰 Voice-Enabled Finance Assistant (Learning Journey)

**A full-stack AI project optimized for learning modern web development, API integration, and LLM orchestration.**

## 🏗 Architecture & Tech Stack

This project is built using a "Learn-As-You-Go" architecture designed to bridge the gap between superficial knowledge and deep understanding.

| Layer | Technology | Key Learning Concepts |
| :--- | :--- | :--- |
| **Frontend** | React + Vite | Component-based UI, State Management, Hooks |
| **Backend** | FastAPI | Async Python, Pydantic Models, API Documentation |
| **Database** | PostgreSQL | SQL Queries, SQLAlchemy ORM |
| **AI Logic** | Anthropic Claude API | Prompt Engineering, Function Calling, Structured Data |
| **Voice** | Web Speech API → Deepgram | Real-time Audio Streaming, STT/TTS |
| **DevOps** | Docker + Render/Railway | Containerization, Cloud Deployment, CI/CD |

---

## 📅 The Build Plan (6 Sprints)

### 🚀 Sprint 1: Backend & Database Foundation
**Goal:** Establish a robust API connected to a relational database.
* **Duration:** 2-3 Days
* **What to Build:**
    * `POST /api/accounts`: Add new accounts.
    * `GET /api/accounts/{name}`: Retrieve account details.
    * `GET /api/balance/{acc_no}`: Check balances.
* **Tasks:**
    1. Set up Python environment (`venv`, `fastapi`, `uvicorn`, `sqlalchemy`).
    2. Design `accounts` table schema (id, name, account_no, balance).
    3. Seed database with dummy data.
    4. Verify endpoints via Swagger UI (`/docs`).

### 🎨 Sprint 2: Frontend Fundamentals
**Goal:** Build a reactive user interface to interact with the backend.
* **Duration:** 2-3 Days
* **What to Build:**
    * Search Box component for querying accounts.
    * Result Display component for showing balances.
* **Tasks:**
    1. Initialize React via Vite (`npm create vite@latest`).
    2. Build `SearchBox.jsx` and `ResultDisplay.jsx`.
    3. Implement `axios` or `fetch` to call FastAPI.
    4. Configure CORS in FastAPI to allow frontend communication.

### 🧠 Sprint 3: AI Intelligence Layer
**Goal:** Integrate an LLM to handle natural language queries.
* **Duration:** 2-3 Days
* **What to Build:**
    * `POST /api/query`: Endpoint that accepts "What is John's balance?" and returns the answer.
* **Tasks:**
    1. Get Anthropic API Key.
    2. Implement System Prompts to extract structured data (Name/Account No) from natural text.
    3. Chain the logic: **User Query** → **Extract Data** → **Query DB** → **Generate Natural Response**.

### 🎤 Sprint 4: Voice Input (Speech-to-Text)
**Goal:** Move from typing to talking.
* **Duration:** 2 Days
* **What to Build:**
    * Microphone interface in React.
    * Audio capture and processing logic.
* **Tasks:**
    1. Implement browser-native **Web Speech API** (Phase 1).
    2. Upgrade to **Deepgram SDK** for higher accuracy (Phase 2).
    3. Pipe transcribed text directly into the Sprint 3 AI endpoint.

### 🗣 Sprint 5: Voice Output (Text-to-Speech)
**Goal:** Complete the conversation loop.
* **Duration:** 1-2 Days
* **What to Build:**
    * Audio playback of the AI's response.
* **Tasks:**
    1. Implement `window.speechSynthesis` (Browser TTS).
    2. (Optional) Upgrade to **ElevenLabs** for realistic AI voices.

### 🚢 Sprint 6: Deployment & DevOps
**Goal:** Make the application live and accessible.
* **Duration:** 2-3 Days
* **Tasks:**
    1. **Dockerize** the backend (create `Dockerfile`).
    2. Deploy database on Railway/Render.
    3. Deploy backend to cloud provider.
    4. Deploy frontend to Vercel/Netlify.
    5. Manage environment variables (`DATABASE_URL`, `API_KEYS`).

---

## 🛠️ Daily Workflow & Methodology

To maximize learning, follow this cycle every session:

1. **Build (1-2 Hours):** Write code for the current sprint.
2. **Break It:** Intentionally modify code to see what fails (learn by debugging).
3. **Document:** Write 3 sentences in a daily log about what you learned.
4. **Review:** Commit code and ask for feedback.

### Getting Started

```bash
# Clone repository
git clone <your-repo-url>

# Backend Setup
cd backend
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn sqlalchemy psycopg2-binary

# Frontend Setup
cd ../frontend
npm install
npm run dev