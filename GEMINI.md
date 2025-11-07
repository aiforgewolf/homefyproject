# GEMINI.md: AI Family Assistant

This document provides the instructional context for developing the AI Family Assistant project. It outlines the project's purpose, architecture, and development guidelines.

## Project Overview

The AI Family Assistant is a web-based application designed to be a central, intelligent hub for family organization. The core of the application is a conversational AI that allows users to manage documents, schedules, finances, and other household information using natural language.

**Key Features:**
- **Conversational UI:** A chat-based interface for all interactions.
- **Intelligent Document Management:** Automatic classification and categorization of uploaded files (manuals, IDs, recipes, etc.).
- **Proactive Notifications:** The AI will provide timely reminders for things like expiring identity documents.
- **Calendar and Event Management:** Create and manage family events through natural language.
- **Family Finance Tracking:** A secure, manual-entry system for tracking family and individual finances.

**Architecture:**
- **Frontend:** A Next.js application written in TypeScript, styled with Tailwind CSS.
- **Backend:** An API built with Python and the FastAPI framework.
- **AI/Data:** The backend will leverage a vector database for semantic search and an NLP pipeline to understand user intent.

---

## Building and Running

### Frontend (`/frontend`)

The frontend is a standard Next.js application.

1.  **Install Dependencies:**
    ```bash
    cd frontend
    npm install
    ```

2.  **Run Development Server:**
    ```bash
    npm run dev
    ```
    The application will be available at `http://localhost:3000`.

### Backend (`/backend`)

The backend is a Python application powered by FastAPI.

1.  **Create Virtual Environment & Install Dependencies:**
    ```bash
    cd backend
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt 
    ```
    *(Note: `requirements.txt` will be created in the next steps).*

2.  **Run Development Server:**
    ```bash
    uvicorn main:app --reload
    ```
    The API will be available at `http://localhost:8000`.

---

## Development Conventions

- **Code Style:** The frontend uses ESLint for code quality. The backend should adhere to PEP 8 standards.
- **Type Safety:** TypeScript is used in the frontend to ensure type safety. Python type hints should be used in the backend.
- **Separation of Concerns:** The `frontend` and `backend` are maintained in separate directories and communicate via a REST API.
- **Security:** Financial data is handled through a manual-entry system to ensure user privacy and data security. No direct connections to financial institutions will be made in the prototype.
