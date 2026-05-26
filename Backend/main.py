from fastapi import FastAPI, UploadFile, File
import PyPDF2
import requests
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from utils import extract_text, extract_claims, verify_claim

app = FastAPI()

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "FastAPI Working"}

# Extract text
def extract_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# Extract claims
def extract_claims(text):
    sentences = text.split(".")
    return [s.strip() for s in sentences if any(char.isdigit() for char in s)][:5]

# Search API
def search_google(query):
    url = "https://serpapi.com/search.json"
    params = {
        "q": query,
        "api_key": "YOUR_SERPAPI_KEY"
    }
    res = requests.get(url, params=params)
    return res.json()

# Verify claim
def verify_claim(claim):
    try:
        data = search_google(claim)
        snippet = data["organic_results"][0]["snippet"]

        if any(word in snippet.lower() for word in claim.lower().split()):
            return "Verified", snippet
        else:
            return "Inaccurate", snippet

    except:
        return "False", "No data found"

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    content = await file.read()

    with open("temp.pdf", "wb") as f:
        f.write(content)

    with open("temp.pdf", "rb") as f:
        text = extract_text(f)

    claims = extract_claims(text)

    results = []

    for c in claims:
        status, info = verify_claim(c)
        results.append({
            "claim": c,
            "status": status,
            "info": info
        })

    return results