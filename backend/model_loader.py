import torch
from PIL import Image
import torchvision.transforms as transforms
from torchvision.utils import save_image
from datetime import datetime
from datetime import datetime

import sys
import os

sys.path.append("../ml")

from generator_model import Generator
from db import save_generation_record

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

generator = Generator().to(device)

model_path = "../ml/saved_models/generator.pth"

generator.load_state_dict(
    torch.load(model_path, map_location=device)
)

generator.eval()

def generate_fake_image():
    z = torch.randn(1, 100).to(device)

    with torch.no_grad():
        fake_image = generator(z)

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"synthetic_medical_scan_{timestamp}.png"
    output_path = f"../outputs/{filename}"

    save_image(fake_image, output_path, normalize=True)

    save_generation_record(filename, "Synthetic Medical Scan")

    return output_path