
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="GB BAWAL AI FACTORY",
    description="Comedy, Entertainment, Suspense and Storytelling Engine"
)

class StoryRequest(BaseModel):
    topic: str
    genre: str = "Comedy"
    duration: int = 35

@app.get("/")
def home():
    return {
        "project": "GB BAWAL AI FACTORY",
        "status": "ready",
        "engine": "Storytelling Engine"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/story-plan")
def story_plan(data: StoryRequest):
    return {
        "topic": data.topic,
        "genre": data.genre,
        "duration": data.duration,
        "story_rules": [
            "Open a Curiosity Loop",
            "Tell One Story",
            "Add Real Tension",
            "Make It Visual",
            "Lead With Emotion",
            "Add a Ticking Clock",
            "Echo the Beginning at the End"
        ],
        "status": "story request received"
    }
  
