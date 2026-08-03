# 🎓 SmartCampus AI - Next-Gen Campus Operating System

**SmartCampus AI** is an end-to-end, production-ready campus management system and AI assistant platform built with **Python 3.12** and **Streamlit**. It provides automated notice boards, placement drive trackers, workshop registration hubs, real-time analytics dashboards, role-based authentication, and a multi-provider AI Assistant (OpenAI, Gemini, Groq).

---

## 🌟 Key Features

1. **Authentication & Session Security**
   - User Registration with live validation (Email, Phone, Student ID, Password strength).
   - Password Hashing using `bcrypt`.
   - Role-Based Access Control (Student, Faculty, Admin).
   - "Remember Me" session tracking and auto-login simulation.

2. **Smart Home & Landing Hub**
   - Dynamic Hero Banner with campus metrics.
   - Latest Notices ticker and upcoming workshop highlights.
   - Quick Action buttons and quick AI Assistant card.

3. **Analytics Dashboard**
   - High-impact KPI stat cards (Total Students, Active Notices, Placements, Workshops).
   - Interactive Plotly Charts:
     - Placement roles breakdown (Pie Chart)
     - Notices by category (Bar Chart)
     - Student registration trend (Line Chart)
   - Real-time recent activity stream.

4. **Notice Board (CRUD)**
   - Add, Edit, Delete, Search, and Sort notices.
   - Categorized by Academic, Exam, Holiday, Events, and Important.
   - Pagination & multi-field search.

5. **Placement Hub (CRUD)**
   - Track companies, job roles, salary packages, eligibility criteria, and deadlines.
   - Apply link redirection and status tags (Upcoming, Active, Closed).

6. **Workshop Hub (CRUD)**
   - Workshop management with trainer profiles, seat limits, venue details, and registration links.

7. **Multi-Provider AI Campus Assistant**
   - Supports **OpenAI (GPT-4o/3.5-turbo)**, **Google Gemini**, and **Groq (Llama 3)**.
   - Built-in RAG-like Campus Knowledge Base fallback when no API key is provided.
   - Enter API key directly in **Settings** or via environment variables.

8. **Settings & Customization**
   - Profile management and password updates.
   - Dark & Light UI theme toggle with CSS variable adaptation.
   - AI Provider selection & key manager.

9. **Thread-Safe JSON Database Engine**
   - Custom `JSONDatabase` manager built with `filelock` for concurrent file access safety.
   - Auto-creates `users.json`, `notices.json`, `placements.json`, `workshops.json`, and `settings.json`.

---

## 📂 Project Architecture

```
SmartCampusAI/
│
├── app.py                  # Main Entry Point & Page Router
├── requirements.txt        # Production Dependencies
├── render.yaml             # Render Cloud Deployment Blueprint
├── Procfile                # Gunicorn/Streamlit Process File
├── README.md               # Documentation
├── .env.example            # Environment variables template
│
├── assets/
│   ├── logo.png            # Application Brand Logo
│   ├── styles.css          # Custom Modern CSS Design System
│   └── background.jpg      # Header & Auth Background Image
│
├── pages/
│   ├── Home.py             # Landing Page & Campus Overview
│   ├── Dashboard.py        # Analytics & Plotly Visualizations
│   ├── NoticeBoard.py      # Notice CRUD & Search System
│   ├── Placements.py       # Placement Tracker & Eligibility
│   ├── Workshops.py        # Workshop Hub & Seat Tracker
│   ├── Settings.py         # Profile & AI Key Management
│   ├── Login.py            # Login UI with validation
│   └── Register.py         # Student/Staff Registration
│
├── database/
│   ├── users.json          # User Accounts & Credentials
│   ├── notices.json        # Campus Notices Data
│   ├── placements.json     # Placement Drives Data
│   ├── workshops.json      # Workshop Events Data
│   └── settings.json       # App Settings & Configurations
│
├── services/
│   ├── auth.py             # Auth & Session Logic
│   ├── database.py         # File-Locked JSON DB Engine
│   ├── notice_service.py   # Notice CRUD Service
│   ├── placement_service.py # Placement CRUD Service
│   ├── workshop_service.py # Workshop CRUD Service
│   ├── dashboard_service.py # Analytics Aggregator
│   └── ai_service.py       # OpenAI / Gemini / Groq AI Integration
│
├── utils/
│   ├── helpers.py          # Formatting & HTML Helpers
│   ├── validators.py       # Input Regex & Strength Checks
│   ├── security.py        # bcrypt Hashing & Tokens
│   └── session.py         # Streamlit Session State Manager
│
└── components/
    ├── sidebar.py          # Responsive Navigation Sidebar
    ├── navbar.py           # Top Greeting & Notification Bar
    ├── cards.py            # Styled UI Card Generators
    └── footer.py           # Footer Bar & Status
```

---

## 🚀 Quick Start Guide (Local Development)

### 1. Clone & Install Dependencies

```bash
git clone https://github.com/your-repo/smartcampus-ai.git
cd smartcampus-ai

# Create virtual environment (optional but recommended)
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 2. Environment Setup

Create `.env` file from template:

```bash
cp .env.example .env
```

Add your optional API keys (OpenAI / Gemini / Groq).

### 3. Launch Streamlit Application

```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`.

---

## ☁️ Deployment on Render

1. Push your code to GitHub repository.
2. Log in to [Render.com](https://render.com) and click **New > Web Service**.
3. Connect your GitHub repository.
4. Select environment **Python** and configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
5. Alternatively, select **Blueprint** and use `render.yaml` automatically.
6. Click **Create Web Service**.

---

## 🛡️ License & Credits

Built with ❤️ by Senior Full Stack AI Engineers. SmartCampus AI 2026.
