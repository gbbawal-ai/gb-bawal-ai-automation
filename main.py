from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from trend_engine import TrendEngine
from story_engine import StoryEngine
from seo_engine import SEOEngine

app = FastAPI(
    title="GB BAWAL AI FACTORY",
    description="Comedy, Entertainment and Suspense Automation",
    version="1.0"
)

trend = TrendEngine()
story = StoryEngine()
seo = SEOEngine()


class VideoRequest(BaseModel):
    topic: str
    genre: str = "Comedy"


@app.get("/")
def home():
    return {
        "project": "GB BAWAL AI FACTORY",
        "status": "running",
        "engines": [
            "Trend Research",
            "Story Generator",
            "YouTube SEO"
        ]
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/trend/{genre}")
def get_trend_plan(genre: str):
    return trend.create_research_plan(genre)


@app.post("/create-story")
def create_story(data: VideoRequest):
    return story.create_story_brief(
        data.topic, data.genre
    )


@app.post("/create-seo")
def create_seo(data: VideoRequest):
    return seo.generate_seo(
        data.topic, data.genre
    )
    
@app.get("/dashboard")
def dashboard():
    return FileResponse("dashboard.html")
