from fastapi import APIRouter
from fastapi.responses import FileResponse

from model_loader import generate_fake_image

router = APIRouter()

@router.get("/generate")
def generate():

    image_path = generate_fake_image()

    return FileResponse(image_path)