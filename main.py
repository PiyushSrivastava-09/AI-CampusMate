
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="AI CampusMate",
    description="An Intelligent Student Learning and Management Platform",
    version="1.0.0"
)

# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to AI CampusMate!",
        "status": "Backend is running successfully"
    }

# Test API
@app.get("/test")
def test():
    return {
        "message": "AI CampusMate API is working!"
    }
