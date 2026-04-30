from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/analyze")
def analyze_text(data: dict):
    text=data.get("text","")

    words=len(text.split())
    characters=len(text)

    return {
        "word_count": words,
        "character_count": characters
    }