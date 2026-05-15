from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from db import get_generation_history
from auth import router as auth_router

from model_loader import generate_fake_image
from db import save_generation_record

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)

@app.get("/")
def home():
    return {"message": "GAN Medical Image Generator API Running"}

@app.get("/generate")
def generate():

    image_path = generate_fake_image()

    return FileResponse(image_path, media_type="image/png")

@app.get("/history")
def history():
    return get_generation_history()

@app.get("/outputs/{filename}")
def get_output_image(filename: str):
    return FileResponse(f"../outputs/{filename}", media_type="image/png")

@app.get("/outputs/{filename}")
def get_output_image(filename: str):
    return FileResponse(f"../outputs/{filename}", media_type="image/png")


@app.get("/health")
def health_check():
    return {
        "backend": "online",
        "mongodb": "connected",
        "model": "loaded"
    }