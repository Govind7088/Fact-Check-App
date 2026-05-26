#  Fact-Check AI Web App

##  Overview
This project is a Fact-Checking Web Application that verifies claims from uploaded PDF documents using live web data.

##  Features
- Upload PDF documents
- Extract factual claims (numbers, stats, dates)
- Verify claims using Google Search (SerpAPI)
- Classify results:
  -  Verified
  -  Inaccurate
  -  False
- Display source links

##  Tech Stack
### Frontend
- React.js
- CSS

### Backend
- FastAPI
- Python

### APIs
- SerpAPI (Google Search)

##  Project Structure
- fact-check-app/
│── backend/
│── frontend/
│── README.md

##  Setup Instructions
### 1. Clone Repo
git remote add origin https://github.com/your-username/fact-check-app.git
cd fact-check-app

### 2. Run Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

### 3. Run Frontend
cd frontend
npm install
npm start

## Deployment

- Frontend → Vercel
- Backend → Render

## Future Improvements
- Add OpenAI for smarter claim extraction
- Improve UI/UX
- Add confidence score

## Author
Govind Maurya