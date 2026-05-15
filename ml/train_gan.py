import os
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torchvision.utils import save_image
from generator_model import Generator, Discriminator

os.makedirs("saved_models", exist_ok=True)
os.makedirs("../outputs", exist_ok=True)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

latent_dim = 100
batch_size = 64
epochs = 20
lr = 0.0002

transform = transforms.Compose([
    transforms.Resize((28, 28)),
    transforms.ToTensor(),
    transforms.Normalize([0.5], [0.5])
])

dataset = datasets.FashionMNIST(
    root="dataset",
    train=True,
    transform=transform,
    download=True
)

dataloader = torch.utils.data.DataLoader(
    dataset,
    batch_size=batch_size,
    shuffle=True
)

generator = Generator().to(device)
discriminator = Discriminator().to(device)

loss_fn = nn.BCELoss()
optimizer_G = optim.Adam(generator.parameters(), lr=lr)
optimizer_D = optim.Adam(discriminator.parameters(), lr=lr)

for epoch in range(epochs):
    for i, (imgs, _) in enumerate(dataloader):
        real_imgs = imgs.to(device)
        valid = torch.ones(imgs.size(0), 1).to(device)
        fake = torch.zeros(imgs.size(0), 1).to(device)

        optimizer_D.zero_grad()

        real_loss = loss_fn(discriminator(real_imgs), valid)

        z = torch.randn(imgs.size(0), latent_dim).to(device)
        gen_imgs = generator(z)

        fake_loss = loss_fn(discriminator(gen_imgs.detach()), fake)
        d_loss = (real_loss + fake_loss) / 2

        d_loss.backward()
        optimizer_D.step()

        optimizer_G.zero_grad()

        z = torch.randn(imgs.size(0), latent_dim).to(device)
        gen_imgs = generator(z)

        g_loss = loss_fn(discriminator(gen_imgs), valid)

        g_loss.backward()
        optimizer_G.step()

    print(f"Epoch [{epoch+1}/{epochs}] D Loss: {d_loss.item():.4f} | G Loss: {g_loss.item():.4f}")

    save_image(gen_imgs[:25], f"../outputs/epoch_{epoch+1}.png", nrow=5, normalize=True)

torch.save(generator.state_dict(), "saved_models/generator.pth")
print("Training complete. Model saved.")