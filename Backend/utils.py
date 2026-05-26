import PyPDF2
import requests

SERP_API_KEY = "YOUR_SERPAPI_KEY"

# Extract text
def extract_text(file_path):
    reader = PyPDF2.PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# Extract claims
def extract_claims(text):
    sentences = text.split(".")
    claims = [s.strip() for s in sentences if any(char.isdigit() for char in s)]
    return claims[:5]

# Search Google
def search_google(query):
    url = "https://serpapi.com/search.json"
    params = {
        "q": query,
        "api_key": SERP_API_KEY
    }
    response = requests.get(url, params=params)
    return response.json()

# Verify claim
def verify_claim(claim):
    try:
        data = search_google(claim)
        result = data["organic_results"][0]

        snippet = result["snippet"]
        link = result["link"]

        if any(word in snippet.lower() for word in claim.lower().split()):
            return "Verified", f"{snippet} (Source: {link})"
        else:
            return "Inaccurate", f"{snippet} (Source: {link})"

    except:
        return "False", "No reliable data found"