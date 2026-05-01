# AI-Powered Product Recommendation System

A full-stack product recommendation system featuring personalized suggestions, visual search, and a smart alert system.

## Tech Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React (TypeScript) + Tailwind CSS
- **Database:** MySQL
- **AI/ML:** CLIP (Visual Similarity), Scikit-learn (Collaborative & Content Filtering)

## Project Structure

- `backend/`: FastAPI application logic, models, and services.
- `frontend/`: React application with TypeScript and Tailwind CSS.
- `sql/`: Database schema and migration scripts.

## Setup Instructions

### Database
1. Ensure MySQL is installed and running.
2. Create the database: `CREATE DATABASE recommendation_db;`
3. Run `sql/schema.sql` to create tables.

### Backend
1. `cd backend`
2. `pip install -r requirements.txt`
3. Configure `.env` with your database and SMTP credentials.
4. Run: `uvicorn app.main:app --reload`

### Frontend
1. `cd frontend`
2. `npm install`
3. Run: `npm run dev`

## Features

1. **User Signal Collection:** Real-time tracking of views, clicks, and purchases.
2. **Recommendation Engine:** Blended results from Collaborative, Content-based, and Visual similarity models.
3. **Visual Similarity Search:** Upload images to find similar products using CLIP embeddings.
4. **Personalized Offer Engine:** User segmentation and targeted discount generation.
5. **Smart Alert System:** Background worker for back-in-stock, price drop, and abandoned cart notifications via email.
6. **Feedback Loop:** Continuous model refinement based on user interactions.
