# 🚀 Smart Resume Analyzer

A full-stack, AI-powered Resume Analyzer designed to evaluate resumes against job descriptions, provide an Applicant Tracking System (ATS) compatibility score, and generate actionable, data-driven insights. 

Built with **React (Vite), Tailwind CSS v4, and Python (FastAPI)**, this product-grade application utilizes NLP techniques (TF-IDF + Cosine Similarity) and intelligent rule-based heuristics to help candidates optimize their resumes for specific target roles.

---

## ✨ Core Features

### 🧠 1. Advanced NLP Matching Engine
- Uses **scikit-learn**'s `TfidfVectorizer` and **NLTK** to process text.
- Calculates a weighted **ATS Compatibility Score** based on three pillars:
  - **Skills Match (40%)**: Hard technical keyword intersections.
  - **Experience Match (30%)**: Heuristic analysis of action verbs and quantifiable metrics.
  - **Keywords Match (30%)**: Overall contextual TF-IDF cosine similarity between the resume and the Job Description.

### 📊 2. Resume Strength Heatmap
- Automatically detects standard resume sections (`Skills`, `Projects`, `Experience`, `Education`).
- Calculates individual strength scores for each section based on content density and structural integrity.
- Renders a visually intuitive 2x2 Heatmap grid to instantly highlight weak spots in the resume structure.

### 🧾 3. Bullet Point Quality Analyzer
- Extracts individual experience/project bullet points from the text.
- Performs micro-analysis on each line to ensure it follows the "Action-Impact" resume formula.
- Flags missing **Action Verbs** (e.g., *Spearheaded*, *Developed*) and missing **Quantified Metrics** (e.g., *20%*, *$1M*).
- Provides direct, actionable suggestions to rewrite passive lines into strong, impactful bullet points.

### 🎯 4. Role-Based Scoring
- Allows users to select a target role (e.g., Software Engineer, Data Analyst, Backend Developer).
- Dynamically adjusts backend keyword targeting and applies role-specific score multipliers.

### 🎨 5. Premium Dashboard UI
- **Tech Stack**: React + Vite, Tailwind CSS v4, Framer Motion, Recharts.
- Features a beautiful dark mode UI with glassmorphism aesthetics, dynamic radial progress bars, animated transitions, and interactive data visualization charts.
- Supports both **File Upload (.pdf, .txt)** and **Raw Text Paste** for both Resumes and Job Descriptions.

---

## 🏗️ Technology Stack

**Frontend:**
- React 18 (Vite)
- Tailwind CSS v4 (Styling)
- Framer Motion (Animations)
- Recharts (Data Visualization)
- Lucide React (Icons)
- Axios (HTTP Client)

**Backend:**
- Python 3
- FastAPI (High-performance API framework)
- Uvicorn (ASGI server)
- scikit-learn (Machine Learning & TF-IDF)
- NLTK (Natural Language Toolkit for stopwords & tokenization)
- pdfplumber (Robust PDF text extraction)
- python-multipart (File handling)

---

## 📂 Project Structure

```text
Smart_Resume_Analyzer/
│
├── backend/
│   ├── main.py              # FastAPI application & API endpoints
│   ├── analyzer.py          # TF-IDF, Cosine Sim, and Score Breakdown logic
│   ├── parser.py            # PDF parsing utility
│   ├── suggestions.py       # Section Detection & Bullet Point Analyzer
│   └── venv/                # Python virtual environment
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main App & Upload Interface
│   │   ├── index.css        # Tailwind v4 configuration
│   │   └── components/
│   │       ├── Dashboard.jsx   # Results visualization and Heatmap
│   │       ├── Charts.jsx      # Recharts visualizations
│   │       └── Suggestions.jsx # General resume improvements
│   ├── package.json
│   └── vite.config.js       # Vite + Tailwind v4 config
│
├── run.bat                  # One-click startup script for Windows
├── sample_resume.txt        # Demo resume for testing
└── sample_job_description.txt # Demo JD for testing
```

---

## 🚀 How to Run Locally

### Prerequisites
- Node.js (v18+)
- Python (3.9+)

### One-Click Start (Windows)
Simply double-click the `run.bat` file in the root directory. This will automatically activate the Python virtual environment, start the FastAPI backend on port `8000`, and launch the Vite frontend development server on port `5173`.

### Manual Setup

**1. Start the Backend:**
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install fastapi uvicorn pypdf2 pdfplumber scikit-learn nltk python-multipart
uvicorn main:app --reload
```

**2. Start the Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:5173` in your browser.

---

## 💡 Usage Example
1. Open the application.
2. Ensure the **"Target Role"** dropdown is set accurately.
3. Copy the text from `sample_job_description.txt` into the Job Description text box.
4. Switch to the **Text** tab in the Resume section and paste the contents of `sample_resume.txt`.
5. Click **Analyze Compatibility** to view the intelligent dashboard breakdown, heatmap, and bullet point audit.
