# 🛍️ AI-Powered Product Recommendation System

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=flat&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-18+-61DAFB?style=flat&logo=react&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-3178C6?style=flat&logo=typescript&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-4479A1?style=flat&logo=mysql&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-3.0+-06B6D4?style=flat&logo=tailwindcss&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

A full-stack product recommendation system featuring personalized suggestions, visual search capabilities, and a smart alert system — powered by a hybrid AI/ML engine combining collaborative filtering, content-based filtering, and CLIP-based visual similarity.

---

## 📋 Table of Contents

- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Features](#-features)
- [Setup Instructions](#-setup-instructions)
- [Environment Variables Reference](#-environment-variables-reference)
- [API Documentation](#-api-documentation)
- [Deployment Guide](#-deployment-guide)

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | FastAPI (Python 3.10+) |
| **Frontend** | React 18 + TypeScript + Tailwind CSS |
| **Database** | MySQL 8.0+ |
| **AI/ML** | CLIP (Visual Similarity), Scikit-learn (Collaborative & Content Filtering) |

---

## 📁 Project Structure

```
.
├── backend/          # FastAPI application — routes, models, and services
├── frontend/         # React + TypeScript UI with Tailwind CSS
└── sql/              # Database schema and migration scripts
```

---

## ✨ Features

- **User Signal Collection** — Real-time tracking of views, clicks, and purchases to build behavioral profiles.
- **Hybrid Recommendation Engine** — Blends results from Collaborative Filtering, Content-Based Filtering, and Visual Similarity models for high-quality suggestions.
- **Visual Similarity Search** — Upload any product image to find visually similar items using CLIP embeddings.
- **Personalized Offer Engine** — Segments users and generates targeted discounts tailored to individual preferences.
- **Smart Alert System** — Background worker that sends email notifications for back-in-stock items, price drops, and abandoned carts.
- **Feedback Loop** — Continuously refines recommendations based on real-time user interactions.

---

## ⚙️ Setup Instructions

### Prerequisites

- Python 3.10+
- Node.js 18+
- MySQL 8.0+

### 1. Database

```bash
# Start MySQL and create the database
mysql -u root -p -e "CREATE DATABASE recommendation_db;"

# Apply the schema
mysql -u root -p recommendation_db < sql/schema.sql
```

### 2. Backend

```bash
cd backend
pip install -r requirements.txt

# Copy and configure environment variables
cp .env.example .env
# Edit .env with your DB credentials and SMTP settings

# Start the development server
uvicorn app.main:app --reload
```

> The API will be available at `http://localhost:8000`

### 3. Frontend

```bash
cd frontend
npm install

# Start the development server
npm run dev
```

> The app will be available at `http://localhost:5173`

---

## 🔐 Environment Variables Reference

Create a `.env` file in the `backend/` directory based on `.env.example`. Below is a full reference of all supported variables:

### Database

| Variable | Description | Example |
|---|---|---|
| `DB_HOST` | MySQL host address | `localhost` |
| `DB_PORT` | MySQL port | `3306` |
| `DB_NAME` | Database name | `recommendation_db` |
| `DB_USER` | Database username | `root` |
| `DB_PASSWORD` | Database password | `yourpassword` |

### SMTP / Email Alerts

| Variable | Description | Example |
|---|---|---|
| `SMTP_HOST` | SMTP server host | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP server port | `587` |
| `SMTP_USER` | SMTP login email | `you@example.com` |
| `SMTP_PASSWORD` | SMTP login password / app password | `yourapppassword` |
| `EMAIL_FROM` | Sender display address | `alerts@yourdomain.com` |

### Application

| Variable | Description | Default |
|---|---|---|
| `SECRET_KEY` | JWT signing secret | _(required)_ |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token TTL in minutes | `60` |
| `CLIP_MODEL_NAME` | CLIP model variant to use | `openai/clip-vit-base-patch32` |

---

## 📡 API Documentation

Once the backend is running, interactive API docs are available at:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

### Key Endpoints

#### Authentication

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/auth/register` | Register a new user |
| `POST` | `/auth/login` | Obtain a JWT access token |

#### Recommendations

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/recommendations/{user_id}` | Get personalized product recommendations for a user |
| `POST` | `/recommendations/visual-search` | Upload an image to find visually similar products |

#### User Signals

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/signals/event` | Log a user interaction event (view, click, purchase) |

#### Alerts

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/alerts/subscribe` | Subscribe to alerts for a product (price drop, back-in-stock) |
| `DELETE` | `/alerts/unsubscribe/{alert_id}` | Remove an alert subscription |

#### Offers

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/offers/{user_id}` | Retrieve personalized discount offers for a user |

---

## 🚀 Deployment Guide

### Backend (Docker + Uvicorn)

**1. Build and run the Docker image:**

```bash
cd backend
docker build -t recommendation-backend .
docker run -d \
  --env-file .env \
  -p 8000:8000 \
  recommendation-backend
```

**2. (Optional) Use Gunicorn for production:**

```bash
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### Frontend (Static Build)

```bash
cd frontend
npm run build
# Output is in the dist/ folder — serve with any static host
```

**Serve with Nginx (example config):**

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    root /var/www/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api/ {
        proxy_pass http://localhost:8000/;
    }
}
```

### Database (Production)

For production, it is strongly recommended to:

- Use a managed MySQL service (e.g., AWS RDS, PlanetScale, or Cloud SQL).
- Enable SSL connections by setting `DB_SSL=true` in your `.env`.
- Use a dedicated database user with limited privileges instead of `root`.

### Background Worker

The smart alert worker runs as a separate process. Start it alongside the main API:

```bash
cd backend
python -m app.workers.alert_worker
```

> For production, manage this process with **systemd**, **Supervisor**, or a container orchestrator such as Docker Compose or Kubernetes.