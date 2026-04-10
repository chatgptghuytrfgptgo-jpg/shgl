# Smart Internal Medicine Disease Diagnosis System (CDSS)
> **نظام الطب الذكي لدعم القرار**

![Project Status](https://img.shields.io/badge/Status-Production%20Ready-success)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.10+-yellow.svg)
![Django](https://img.shields.io/badge/Django-5.0+-green.svg)

## 📋 Project Overview
**Smart Internal Medicine Disease Diagnosis System** is an advanced **Clinical Decision Support System (CDSS)** designed to assist healthcare professionals in diagnosing internal medicine diseases (Diabetes, Heart Disease, Kidney Disease, Liver Disease) using Artificial Intelligence simulations.

The system features a **premium, responsive (RTL) interface** optimized for Arabic users, with dark/light mode support, role-based access, and interactive data visualization.

---

## 🏗 System Architecture

### 1. Technology Stack
*   **Backend**: Django 5.x (Python)
*   **Frontend**: HTML5, TailwindCSS (CDN), JavaScript (ES6+)
*   **Database**: SQLite (Development) / PostgreSQL (Production Ready)
*   **Visualization**: Chart.js
*   **AI Engine**: Mock/Simulation Engine (JavaScript-based for Demo, scalable to TensorFlow/PyTorch backend)

### 2. Key Features
*   **AI-Powered Diagnosis**: Simulates machine learning predictions with confidence scores and SHAP-like explainability.
*   **Interactive Dashboard**: Real-time statistics and visualizations of patient data.
*   **Role-Based Access**:
    *   👨‍⚕️ **Doctor**: Diagnosis, Patient History, Reports.
    *   🛠 **Admin**: System Management, User Roles.
    *   🔬 **Researcher**: Statistics, Model Performance.
*   **Theme System**: Fully fully integrated Dark/Light mode with persistence.
*   **Responsive Design**: Mobile-first architecture working seamlessly on tablets and desktops.

---

## 🚀 How to Run the Project

### Prerequisites
*   Python 3.10 or higher
*   Pip (Python Package Manager)

### 1. Clone & Setup
```bash
# Clone the repository
git clone https://github.com/your-repo/medical-diagnosis-ai.git

# Navigate to project directory
cd Medical-Diagnosis-AI
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\Activate

# Activate (Mac/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run the Server
```bash
python manage.py runserver
```

> Open your browser at: `http://127.0.0.1:8000/`

---

## 🔐 Login Credentials (Simulation)

The system uses a simulated authentication for demonstration purposes (Frontend Auth). You can log in with **any** password.

| Role | Username | Password | Features |
|------|----------|----------|----------|
| **Doctor** | `doctor` | `any` | Diagnosis, Reports |
| **Admin** | `admin` | `any` | Dashboard, User Mgmt |
| **Researcher** | `research` | `any` | Statistics, Models |

---

## 📂 Project Structure

```
Medical-Diagnosis-AI/
├── diagnosis_project/      # CORE: Project settings and configuration
│   ├── settings.py         # Main settings (Apps, DB, Static)
│   ├── urls.py             # Main routing
├── diagnosis_app/          # APP: Main application logic
│   ├── models.py           # Database models (DiagnosisCase, PredictionResult)
│   ├── views.py            # View logic and rendering
│   ├── forms.py            # Form validations
│   ├── urls.py             # App routing
├── templates/              # FRONTEND: HTML Templates
│   ├── base.html           # Master template (Sidebar, Navbar)
│   ├── home.html           # Landing page
│   ├── dashboard.html      # Main dashboard
│   ├── diagnosis.html      # Diagnosis form wizards
│   ├── result.html         # AI Results & Visualization
│   └── auth/               # Login pages
├── static/                 # ASSETS: CSS, JS, Images
│   ├── css/style.css       # Custom styles
│   ├── js/main.js          # UI Logic (Sidebar, Theme)
│   ├── js/mock_ai.js       # AI Simulation Engine
│   └── js/auth.js          # Auth Simulation
├── manage.py               # Django utility
└── db.sqlite3              # Database file
```

---

## 🛠 Feature Documentation

### 🌓 Theme System (Dark/Light)
*   **Mechanism**: Uses CSS Custom Properties (Variables) and Tailwind's `dark:` classes.
*   **Persistence**: Saves user preference in `localStorage`.
*   **Toggle**: Located in the top navbar (Sun/Moon icon).

### 🧠 Mock AI Engine
*   **Location**: `static/js/mock_ai.js`.
*   **Logic**: Uses a probabilistic model to generate "Risk Levels" (Low, Medium, High).
*   **Explainability**: Generates random "Feature Importance" values to simulate SHAP (SHapley Additive exPlanations) charts on the results page.
*   **Delay**: Simulates network latency (1.5s - 3s) for a realistic experience.

### 📊 Dashboard
*   **Tech**: Chart.js.
*   **Data**: Currently renders static/simulated data for demonstration (can be connected to `DiagnosisCase` model API).

---

## ❓ Troubleshooting

**Q: I see a `TemplateSyntaxError`?**
A: Ensure you are using the latest version of the code. Run `python manage.py check` to verify templates.

**Q: Images are not loading?**
A: Ensure `static` files are configured correctly in `settings.py` and `DEBUG = True` is set.

**Q: Can I use this for real medical diagnosis?**
A: **NO.** This is a **demonstration system** and **Academic Project**. It does NOT provide real medical advice. The AI results are simulated.

---

## 🔮 Future Roadmap (Real Production)

1.  **AI Integration**: Replace `mock_ai.js` with a real Flask/FastAPI microservice serving TensorFlow models.
2.  **Auth System**: Switch from Simulation to Django `auth` system (Login/Register/Password Reset).
3.  **Database**: Migrate from SQLite to PostgreSQL.
4.  **Deployment**: Dockerize the application and deploy to AWS/Heroku.

---

**Developed for Academic Defense 2026**
