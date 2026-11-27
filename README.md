# AI Lead Management & Follow-up Assistant

An AI-powered CRM application built using **Python, FastAPI, Streamlit, SQLite and Google Gemini API**. The application helps manage customer leads, evaluate purchase intent, summarize sales conversations and generate personalized follow-up messages using Generative AI.

## Project Overview

Managing customer leads manually can be time-consuming. Sales teams need to track customer information, maintain interaction history, identify promising prospects and follow up at the right time.

This project aims to simplify that workflow using AI-powered lead management and automation.

## Key Features

### 1. Lead Management
- Create, view, update and delete customer leads.
- Store customer and organization information.
- Track lead status and interaction history.
- Import leads using CSV files.

### 2. AI-Based Lead Scoring
- Analyze customer lead information using Google Gemini.
- Generate lead scores between 0 and 100.
- Categorize leads as Hot, Warm or Cold.
- Identify customer purchase intent.
- Recommend appropriate next actions.

### 3. Conversation Summarization
- Analyze saved customer interactions.
- Generate concise conversation summaries.
- Identify customer requirements and objections.
- Extract important information for sales follow-ups.

### 4. AI Follow-up Message Generation
- Generate personalized follow-up messages.
- Use customer and interaction context.
- Help sales teams prepare relevant communication.

### 5. Interactive Dashboard
- Display total leads and lead statistics.
- Visualize lead temperatures and statuses.
- View lead records.
- Export lead data to CSV.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| Google Gemini API | Generative AI integration |
| Pydantic | Data validation |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| Requests | Frontend-to-backend communication |
| Uvicorn | ASGI server |

## Application Architecture

```text
              USER
                |
                v
        STREAMLIT FRONTEND
           (app.py)
                |
                v
          FASTAPI BACKEND
           (main.py)
                |
       +--------+--------+
       |                 |
       v                 v
   SQLITE DB         AI SERVICES
   (Leads and        (Gemini API)
   Interactions)          |
                          v
                 AI-Powered Results
                 - Lead Scoring
                 - Conversation Summary
                 - Follow-up Messages
```

## Project Structure

```text
ai-lead-assistant/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── ai_service.py
│       ├── lead_scoring.py
│       ├── conversation_summarizer.py
│       └── followup_generator.py
│
├── frontend/
│   └── app.py
│
├── test_ai.py
├── test_scoring.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/bhushanp9/AI-Lead-Management-Follow-up-Assistant.git
```

Navigate into the project:

```bash
cd AI-Lead-Management-Follow-up-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

**Security:** Never upload your `.env` file or expose your API key publicly.

### 5. Start the FastAPI Backend

Open a terminal in the project root:

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the Streamlit Frontend

Open another terminal in the project root and activate the virtual environment if necessary.

Run:

```bash
streamlit run frontend/app.py
```

The frontend will open in your browser, normally at:

```text
http://localhost:8501
```

Make sure the FastAPI backend is running while using the frontend.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend status |
| POST | `/leads` | Create a lead |
| GET | `/leads` | Retrieve all leads |
| GET | `/leads/{lead_id}` | Retrieve a specific lead |
| PATCH | `/leads/{lead_id}` | Update a lead |
| DELETE | `/leads/{lead_id}` | Delete a lead |
| POST | `/leads/{lead_id}/interactions` | Add an interaction |
| GET | `/leads/{lead_id}/interactions` | Retrieve interaction history |
| POST | `/leads/{lead_id}/score` | Generate AI lead score |
| POST | `/leads/{lead_id}/summary` | Summarize conversations |
| POST | `/leads/{lead_id}/follow-up` | Generate follow-up message |

## AI Integration

The application integrates Google Gemini API to perform AI-powered tasks.

The AI services are separated into individual modules:

- `ai_service.py` – Handles Gemini API communication.
- `lead_scoring.py` – Evaluates lead quality and purchase intent.
- `conversation_summarizer.py` – Summarizes customer interactions.
- `followup_generator.py` – Generates personalized follow-up messages.

This modular structure makes the application easier to maintain and extend.

## Testing

The project includes separate Python test scripts:

```bash
python test_ai.py
python test_scoring.py
```

API endpoints can also be tested through the FastAPI Swagger documentation.

## Current Project Status

**Completed:**
- FastAPI backend and REST API development.
- SQLite database integration.
- Lead CRUD operations.
- Customer interaction management.
- Gemini API integration.
- AI-based lead scoring.
- Conversation summarization.
- Personalized follow-up generation.
- Streamlit dashboard.
- CSV import and export.
- Initial testing.

**Future Improvements:**
- User authentication and role-based access.
- Automated follow-up reminders.
- Email and WhatsApp integration.
- PostgreSQL database migration.
- Automated testing and improved error handling.
- Cloud backend deployment.
- Production monitoring and security improvements.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building RESTful APIs using FastAPI.
- Integrating Large Language Models into real-world applications.
- Working with Google Gemini API.
- Designing database models using SQLAlchemy.
- Implementing AI-based classification and structured outputs.
- Developing interactive applications using Streamlit.
- Managing Python dependencies and environment variables.
- Using Git and GitHub for version control.
- Debugging API integration and application errors.

## Author

**Bhushan Phule**

GitHub: https://github.com/bhushanp9

---

*This project was developed as a practical exploration of Generative AI, backend development, database management and AI-powered business automation.*
