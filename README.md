# ASTROBIOTIX ANIMATION STUDIOS — AI Anime Movie Generator

This is a **starter backend**, not a finished anime video generator.

## Run on Windows

1. Install Python 3.11 or newer.
2. Extract this ZIP.
3. Open Command Prompt in this folder.
4. Run:

```bat
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
uvicorn main:app --reload
```

5. Open `http://127.0.0.1:8000/docs` in your browser.

## Included endpoints

- `GET /` — service status
- `GET /health` — health check
- `POST /movies` — create a movie project plan
- `GET /movies/{movie_id}` — retrieve a project
- `POST /scenes` — add a scene plan

## Important limitations

- Project data is held in memory and disappears when the server restarts.
- No image/video/audio generation is implemented.
- To generate actual anime footage, integrate a licensed video/image/audio generation provider and add secure API-key handling.
- Do not publish this local URL as a hosted Muse API endpoint. Deploy the app to a hosting provider first, then use the public HTTPS URL.
- FastAPI automatically provides OpenAPI JSON at `/openapi.json` and interactive docs at `/docs` when running.
