# ANPR - Number-Plate Inference Web Application

This repository contains a FastAPI web application that accepts an uploaded image and forwards it to a hosted number-plate inference endpoint. It provides a lightweight web interface and exposes a prediction route with configurable inference parameters.

**Scope:** the repository contains the web/API integration layer. The hosted inference model itself is external and is not implemented in this repository.

## Features

- FastAPI application with a Jinja2-rendered home page.
- Image upload endpoint at `POST /predict`.
- Forwards the image and inference settings (`conf`, `iou`, and `imgsz`) to the configured hosted model endpoint.
- Uses a backend `API_KEY` environment variable for the upstream request.

## Technology

- Python
- FastAPI and Uvicorn
- Requests
- Jinja2
- HTML, CSS, and JavaScript

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/HARSH-0000/ANPR.git
   cd ANPR
   ```

2. Create and activate a virtual environment, then install dependencies:

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Set the upstream service credential in your environment:

   ```powershell
   $env:API_KEY = "your_api_key"
   ```

   On macOS or Linux, use `export API_KEY="your_api_key"`.

4. Start the application:

   ```bash
   uvicorn app:app --reload
   ```

5. Open `http://127.0.0.1:8000`.

The prediction endpoint accepts a multipart image upload and optional form values for confidence threshold (`conf`), IoU threshold (`iou`), and image size (`imgsz`). The upstream inference service must be reachable and accept the configured authorization.

## Project structure

- `app.py` - FastAPI routes and upstream inference request
- `templates/` - HTML page
- `static/` - frontend JavaScript and styles
- `requirements.txt` - Python dependencies
