from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal, Optional
from uuid import uuid4

app = FastAPI(
    title="ANIMORA AI API",
    description="Starter API for planning full-length anime projects. Video generation requires a separately configured provider.",
    version="0.1.0",
)

class MovieRequest(BaseModel):
    title: str = Field(..., min_length=1)
    story: str = Field(..., min_length=20)
    style: Literal["2D", "3D", "both"] = "both"
    mode: Literal["automatic", "manual"] = "automatic"
    target_language: str = "English"

class SceneRequest(BaseModel):
    movie_id: str
    scene_number: int = Field(..., ge=1)
    description: str = Field(..., min_length=5)
    dialogue: Optional[str] = None

movies = {}

@app.get("/")
def home():
    return {"service": "ANIMORA AI API", "status": "running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/movies")
def create_movie(request: MovieRequest):
    movie_id = str(uuid4())
    movies[movie_id] = {
        "id": movie_id,
        "title": request.title,
        "story": request.story,
        "style": request.style,
        "mode": request.mode,
        "target_language": request.target_language,
        "status": "planned",
        "scenes": []
    }
    return {
        "message": "Movie project created. This starter API plans and stores the project; it does not render video yet.",
        "movie": movies[movie_id]
    }

@app.get("/movies/{movie_id}")
def get_movie(movie_id: str):
    movie = movies.get(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie project not found")
    return movie

@app.post("/scenes")
def add_scene(request: SceneRequest):
    movie = movies.get(request.movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie project not found")
    scene = {
        "scene_number": request.scene_number,
        "description": request.description,
        "dialogue": request.dialogue,
        "status": "planned"
    }
    movie["scenes"].append(scene)
    return {"message": "Scene added to the project plan. Video rendering is not configured yet.", "scene": scene}
