# MedGAN Studio — Distributed GAN Inference & Synthetic Medical Imaging System

MedGAN Studio is a full-stack AI-powered medical imaging platform designed to generate synthetic medical-style images using Generative Adversarial Networks (GANs). The system supports multiple medical imaging pipelines including MRI, CT Scan, X-Ray, and Retinal image generation.

This project demonstrates the integration of Deep Learning, FastAPI microservices, MongoDB Atlas cloud storage, and a modern React frontend into a production-style AI application.

---

# 🚀 Project Overview

The platform allows users to:

- Authenticate securely using JWT-based login
- Select different GAN medical imaging models
- Generate synthetic medical scans in real time
- View AI confidence metrics and generation analytics
- Store generation history in MongoDB Atlas
- Download generated outputs
- Track inference latency and model performance

The application simulates a scalable AI inference platform used in medical imaging research and experimentation.

---

# 🧠 Supported GAN Pipelines

- MRI GAN
- CT Scan GAN
- X-Ray GAN
- Retinal GAN

Each model dynamically changes the visualization style and AI analysis pipeline inside the frontend dashboard.

---

# 🛠️ Tech Stack

## Frontend

- React.js
- TailwindCSS
- Recharts
- Axios

## Backend

- FastAPI
- Python
- PyTorch

## Database

- MongoDB Atlas

## AI/ML

- GAN-based synthetic image generation
- Real-time inference simulation
- Dynamic medical imaging visualization

---

# ✨ Key Features

- JWT Authentication System
- Real-time GAN Inference
- Dynamic Model Switching
- Medical Imaging Dashboard
- AI Confidence Analysis
- Downloadable Synthetic Images
- MongoDB Generation History
- Responsive UI Design
- Analytics Visualization

---

# 🏗️ System Architecture

![System Architecture](screenshots/system-architecture.png)

---

# 📦 Installation

## Clone Repository

```bash
git clone https://github.com/Himeshengu/MedGAN-Studio-Distributed-GAN-Inference-Synthetic-Medical-Imaging-System.git

cd MedGAN-Studio-Distributed-GAN-Inference-Synthetic-Medical-Imaging-System
```

---

# ⚙️ Backend Setup

```bash
cd backend

pip3 install -r requirements.txt

python3 -m uvicorn main:app --reload
```

Backend runs on:

```bash
http://127.0.0.1:8000
```

---

# 💻 Frontend Setup

```bash
cd frontend

npm install

npm start
```

Frontend runs on:

```bash
http://localhost:3000
```

---

# 🔍 API Health Endpoint

```bash
GET /health
```

Example Response:

```json
{
  "backend": "online",
  "mongodb": "connected",
  "model": "loaded"
}
```

---

# 📸 Application Preview

## 🔐 Authentication System

![Login Page](screenshots/login-page.png)

---

## 🖥️ Main Dashboard

![Dashboard](screenshots/dashboard-empty.png)

---

## 👁️ Retinal GAN Generation

![Retinal GAN](screenshots/retinal-gan.png)

---

## 🧠 MRI GAN Generation

![MRI GAN](screenshots/mri-gan.png)

---

## 📊 Generation Analytics & History

![Analytics](screenshots/analytics-history.png)

---

# 📈 System Metrics

The dashboard provides:

- Real-time inference latency
- Confidence analysis
- Generation statistics
- Medical imaging analytics
- Historical generation tracking

---

# 🔮 Future Improvements

- Real GAN model training integration
- Docker containerization
- Kubernetes deployment
- AWS EC2 hosting
- CI/CD automation
- Medical dataset integration
- Advanced export/report generation
- Multi-user collaboration support

---

# ⚠️ Disclaimer

This platform is intended for:

- Research
- Educational purposes
- AI experimentation

It is NOT intended for clinical diagnosis or real medical decision-making.

---

# 👨‍💻 Author

Himesh Engu

Master's in Computer Science  
Northern Arizona University

---
