from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from github_service import analyze_repositories

app = FastAPI(title="GitHub Profile Analyzer")

# Serve CSS and JavaScript
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML Templates
templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/user/{username}/analysis")
async def repo_analysis(username: str):
    return await analyze_repositories(username)