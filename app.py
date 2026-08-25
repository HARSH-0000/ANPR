from fastapi import FastAPI, File, UploadFile, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import requests
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Keep this secret on the backend
MODEL_URL = "https://predict-6a8d4c8c1da4f8fb5a338ccb-dproatj77a-el.a.run.app/predict"

API_KEY = os.getenv("API_KEY")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"app_name": "VisionX"}
    )


@app.post("/predict")
async def predict(
    file: UploadFile = File(...),
    conf: float = Form(0.25),
    iou: float = Form(0.7),
    imgsz: int = Form(640)
):

    image_data = await file.read()

    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    files = {
        "file": (
            file.filename,
            image_data,
            file.content_type
        )
    }

    data = {
        "conf": conf,
        "iou": iou,
        "imgsz": imgsz
    }

    response = requests.post(
        MODEL_URL,
        headers=headers,
        data=data,
        files=files,
        timeout=60
    )

    return response.json()