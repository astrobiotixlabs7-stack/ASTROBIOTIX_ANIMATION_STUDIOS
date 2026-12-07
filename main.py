from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from typing import Literal, Optional
from uuid import uuid4
from html import escape

app = FastAPI(title="ASTROBIOTIX ANIMATION STUDIOS API", description="Starter API for anime movie project planning. Video generation is not yet integrated.", version="0.2.0")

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

def html_page(title, body):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | ASTROBIOTIX ANIMATION STUDIOS</title>
<style>body{{font:16px/1.65 Arial,sans-serif;max-width:850px;margin:40px auto;padding:0 20px;color:#222}}h1,h2{{color:#5126a8}}.note{{background:#fff4d6;padding:14px;border-radius:8px}}</style>
</head><body><p><a href="/">ASTROBIOTIX ANIMATION STUDIOS</a></p><h1>{escape(title)}</h1>{body}</body></html>"""

@app.get("/", response_class=HTMLResponse)
def home():
    return html_page("ASTROBIOTIX ANIMATION STUDIOS API", """<p>Starter service for anime movie project planning. It does not currently generate images, audio, or video.</p>
<ul><li><a href="/docs">API documentation</a></li><li><a href="/openapi.json">OpenAPI specification</a></li><li><a href="/privacy">Privacy Policy</a></li><li><a href="/terms">Terms of Service</a></li></ul>""")

@app.get("/privacy", response_class=HTMLResponse)
def privacy():
    return html_page("Privacy Policy", """
<div class="note"><b>Contact:</b> For privacy questions, email astrobiotixlabs7@gmail.com. Review this policy whenever hosting, logging, or AI providers change.</div>
<p><b>Last updated:</b> 7 December 2026</p>
<h2>1. Operator and contact</h2><p>ASTROBIOTIX ANIMATION STUDIOS is an independent project. Privacy questions: astrobiotixlabs7@gmail.com.</p>
<h2>2. Information submitted</h2><p>The current API accepts movie titles, story text, animation style, mode, target language, scene descriptions and optional dialogue. Do not submit passwords, payment-card details or sensitive personal information.</p>
<h2>3. Current data handling</h2><p>In this starter version, project records are held in application memory while the server process runs. They may be lost when the service restarts. There are currently no user accounts, authentication features or persistent project storage.</p>
<h2>4. Hosting and logs</h2><p>The API is hosted by a third-party provider. That provider may process technical information such as request metadata and server logs under its own terms and privacy documentation. Review the provider's current policies for details.</p>
<h2>5. AI providers</h2><p>This starter version does not send story or scene content to an external AI generation provider. If AI image, video, voice or other integrations are added, this policy must be updated to identify the providers and explain what information is shared before launch.</p>
<h2>6. Security and retention</h2><p>Reasonable safeguards should be maintained, but no internet service can guarantee absolute security. In-memory project data is not designed for long-term retention and may disappear when the server restarts.</p>
<h2>7. Children</h2><p>The service is not designed to knowingly collect personal information from children. The operator should set and enforce an appropriate minimum age before public launch.</p>
<h2>8. Changes and contact</h2><p>This policy may change as features and data practices change. Contact: astrobiotixlabs7@gmail.com.</p>""")

@app.get("/terms", response_class=HTMLResponse)
def terms():
    return html_page("Terms of Service", """
<div class="note"><b>Contact:</b> For questions about these Terms, email astrobiotixlabs7@gmail.com. These Terms are a starter template, not legal advice; have them reviewed for your location and intended markets.</div>
<p><b>Last updated:</b> 7 December 2026</p>
<h2>1. Agreement</h2><p>By using ASTROBIOTIX ANIMATION STUDIOS, you agree to these Terms. If you do not agree, do not use the service.</p>
<h2>2. Current service</h2><p>The current starter API creates anime movie project plans and scene descriptions. It does not currently generate images, animation, voices, music or finished video. Features may change.</p>
<h2>3. Your content</h2><p>You retain rights you already hold in content you submit. You are responsible for having the rights and permissions needed to submit and use that content.</p>
<h2>4. Acceptable use</h2><p>Do not use the service to break laws, violate others' rights, distribute malicious code, attempt unauthorized access, disrupt the service or submit content you are not authorized to use.</p>
<h2>5. Availability and storage</h2><p>This is an early-stage service. Project data may be lost when the server restarts. The service may be unavailable, changed or discontinued. Keep your own copies of important work.</p>
<h2>6. Third-party services</h2><p>The service is hosted by a third-party provider. If AI generation or other integrations are added, their terms may also apply and these Terms should be updated before launch.</p>
<h2>7. Disclaimer and liability</h2><p>To the extent permitted by applicable law, the service is provided “as is” and “as available” without a guarantee of uninterrupted or error-free operation. Nothing in these Terms excludes liability that cannot legally be excluded.</p>
<h2>8. Changes and contact</h2><p>These Terms may be updated as the service develops. Contact: astrobiotixlabs7@gmail.com.</p>""")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/movies")
def create_movie(request: MovieRequest):
    movie_id = str(uuid4())
    movies[movie_id] = {"id": movie_id, "title": request.title, "story": request.story,
        "style": request.style, "mode": request.mode, "target_language": request.target_language,
        "status": "planned", "scenes": []}
    return {"message": "Project plan created. This API does not render video yet.", "movie": movies[movie_id]}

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
    scene = {"scene_number": request.scene_number, "description": request.description,
             "dialogue": request.dialogue, "status": "planned"}
    movie["scenes"].append(scene)
    return {"message": "Scene added to project plan. Video rendering is not configured yet.", "scene": scene}
