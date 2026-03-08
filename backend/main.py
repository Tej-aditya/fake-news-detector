from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from detector import NewsDetector
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Fake News Detector API")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

detector = NewsDetector()

class NewsRequest(BaseModel):
    text: str

@app.get("/")
async def root():
    return {"message": "Fake News Detector API is running"}

@app.post("/detect")
async def detect_news(request: NewsRequest):
    if not request.text:
        raise HTTPException(status_code=400, detail="Text is required")
        
    result = detector.predict(request.text)
    return result

@app.post("/message-check")
async def check_message(request: NewsRequest):
    # This endpoint can be used specifically for WhatsApp-style messages
    # It uses the same detector logic but could be expanded for more heuristics
    if not request.text:
        raise HTTPException(status_code=400, detail="Text is required")
        
    result = detector.predict(request.text)
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
