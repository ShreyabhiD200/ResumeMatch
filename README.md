
# ResumeMatch

ResumeMatch is a web-based resume analysis application that compares a candidate's resume with a job description and identifies relevant skill overlap.

The application provides textual similarity scores, skill coverage analysis, missing skill identification, and basic recommendations to help users improve their resumes.

## Features

- Upload resumes in PDF format.
- Extract resume text using PyMuPDF.
- Compare resumes and job descriptions using TF-IDF and cosine similarity.
- Identify technical, programming, data science, business, design, and soft skills using keyword-based matching.
- Calculate skill coverage.
- Identify matched and missing skills.
- Categorize detected job skills into required, preferred, and unspecified categories using keyword-based heuristics.
- Generate recommendations based on analysis results.
- Interactive React-based frontend.
- FastAPI backend for resume processing and analysis.

## Tech Stack

### Frontend
- React
- JavaScript
- Vite
- CSS

### Backend
- Python
- FastAPI
- PyMuPDF
- Scikit-learn

## Project Structure
```
ResumeMatch/
├── backend/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   └── App.css
│   ├── package.json
│   └── ...
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

git clone https://github.com/ShreyabhiD200/ResumeMatch.git

cd ResumeMatch

### 2. Set up the backend

Open a terminal inside the backend folder.

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Start the backend server:

uvicorn main:app --reload --port 8000

The backend will run at:

http://localhost:8000

API documentation:

http://localhost:8000/docs

### 3. Set up the frontend

Open another terminal inside the frontend folder.

Install dependencies:

npm install

Start the development server:

npm run dev

The frontend will run at:

http://localhost:5173

## How It Works

### 1. Resume Text Extraction

The application extracts text from uploaded PDF resumes using PyMuPDF.

### 2. Text Similarity

TF-IDF converts resume and job description text into numerical feature vectors.

Cosine similarity measures the similarity between these vectors.

### 3. Skill Extraction

A predefined skill dictionary and regular expressions identify skills mentioned in both documents.

### 4. Skill Coverage

Skill coverage is calculated as:

Skill Coverage = (Matched Job Skills / Detected Job Skills) × 100

### 5. Recommendations

The application identifies skills not detected in the resume and provides basic suggestions for improving relevant resume descriptions.

## Limitations

- Skill detection relies on a predefined keyword dictionary and may not recognize every skill or variation.
- Keyword detection does not evaluate actual skill proficiency or experience quality.
- Required and preferred skill classification uses nearby keywords and is heuristic-based.
- TF-IDF similarity measures textual overlap, not candidate suitability or hiring probability.
- The application is intended as a preliminary resume analysis tool, not an automated recruitment decision system.

## Future Improvements

- More comprehensive skill recognition.
- Improved natural language processing.
- Semantic similarity using sentence embeddings.
- Resume section analysis.
- More detailed and context-aware recommendations.
- Support for additional document formats.

## Disclaimer

ResumeMatch is an educational resume analysis project. Its scores and recommendations should be treated as preliminary insights and not as predictions of recruitment outcomes.
