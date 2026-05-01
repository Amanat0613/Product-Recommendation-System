from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .api import auth, products, events, recommendations, search, offers, alerts, feedback, admin, users
from .background.alert_worker import start_alert_worker

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Powered Product Recommendation System")

@app.on_event("startup")
def startup_event():
    start_alert_worker()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(products.router, prefix="/api/products", tags=["Products"])
app.include_router(events.router, prefix="/api/events", tags=["Events"])
app.include_router(recommendations.router, prefix="/api/recommendations", tags=["Recommendations"])
app.include_router(search.router, prefix="/api/search", tags=["Search"])
app.include_router(offers.router, prefix="/api/offers", tags=["Offers"])
app.include_router(alerts.router, prefix="/api/alerts", tags=["Alerts"])
app.include_router(feedback.router, prefix="/api/feedback", tags=["Feedback"])
app.include_router(admin.router, prefix="/api/admin", tags=["Admin"])

@app.get("/")
async def root():
    return {"message": "Welcome to the AI-Powered Product Recommendation System API"}
