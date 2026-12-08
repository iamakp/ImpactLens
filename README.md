# 🔍 ImpactLens
### Code Change Impact Analysis & Intelligent Test Prioritization

ImpactLens is a Python-based platform designed to analyze code changes, identify potentially affected components, assess risk, and prioritize relevant tests.

It helps developers understand the possible impact of code modifications before integrating or deploying changes.

---

## 🚀 Key Features

- **Repository Analysis:** Scan public GitHub repositories and identify Python files.
- **Dependency Graph:** Analyze relationships between project files.
- **Impact Analysis:** Identify files potentially affected by code changes.
- **Risk Assessment:** Evaluate the potential risk associated with code modifications.
- **AI-Powered Insights:** Generate explanations of code change impact.
- **Test Prioritization:** Rank relevant tests based on their relationship to changed files.
- **Interactive Dashboard:** Explore analysis results through a Streamlit interface.

---

## 🚀 Live Demo

Explore the deployed ImpactLens application:

- **Frontend Dashboard:** [Launch ImpactLens](https://impactlens-ai-dashboard.streamlit.app/)
- **Backend API:** [ImpactLens API](https://impactlens-api-jd0k.onrender.com)
- **API Documentation:** [Swagger UI](https://impactlens-api-jd0k.onrender.com/docs)

> Note: The free Render backend may take some time to wake up after inactivity.

## 🏗️ Project Architecture

```text
ImpactLens/
│
├── apps/
│   ├── api/
│   │   └── app/
│   │       ├── modules/
│   │       │   ├── repositories/
│   │       │   ├── dependency_graph/
│   │       │   ├── impact_analysis/
│   │       │   ├── risk_scoring/
│   │       │   ├── ai_explanation/
│   │       │   └── test_prioritization/
│   │       └── main.py
│   │
│   └── web/
│       ├── pages/
│       ├── utils/
│       ├── .streamlit/
│       └── streamlit_app.py
│
├── docs/
├── infrastructure/
├── .gitignore
└── README.md
```

---

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| Git | Repository management |
| Abstract Syntax Tree (AST) | Python source-code analysis |
| Pydantic | Data validation |
| Requests | API communication |

---

## 💻 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/iamakp/ImpactLens.git
cd ImpactLens
```

### 2. Create a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install backend dependencies

```bash
cd apps/api
pip install -r requirements.txt
```

### 4. Start the backend

```bash
python -m uvicorn app.main:app
```

Backend API:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 5. Install frontend dependencies

Open another terminal:

```powershell
cd apps/web
pip install -r requirements.txt
```

### 6. Start the Streamlit dashboard

```powershell
python -m streamlit run streamlit_app.py
```

Frontend:

`http://localhost:8501`

---

## 🔄 How ImpactLens Works

```text
       GitHub Repository
               |
               v
       Repository Scanning
               |
               v
        Dependency Analysis
               |
               v
         Impact Analysis
               |
               v
          Risk Scoring
               |
               v
         AI Explanation
               |
               v
      Test Prioritization
               |
               v
       Interactive Dashboard
```

---

## 🎯 Project Objectives

- Understand relationships between source-code files.
- Identify potential impacts of code modifications.
- Improve awareness of code-change risks.
- Help developers focus on relevant tests.
- Make code analysis easier through an interactive dashboard.

---

## 📌 Current Project Status

| Module | Status |
|---|---|
| Repository Scanning | Implemented |
| Dependency Graph | Implemented |
| Impact Analysis | Implemented |
| Risk Assessment | Implemented |
| AI Insights | Implemented |
| Test Prioritization | Implemented |
| Streamlit Dashboard | Implemented |

*Note: Implementation does not necessarily mean every module has completed end-to-end validation.*

---

## 🔮 Future Enhancements

- Support for additional programming languages.
- Pull request integration.
- Improved dependency analysis.
- Automated CI/CD integration.
- More advanced AI-powered code insights.
- Expanded test coverage and validation.

---

## 👨‍💻 Author

**Abhishek Prajapati**

GitHub: [@iamakp](https://github.com/iamakp)

---

⭐ If you find this project interesting, consider giving the repository a star!