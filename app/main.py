
from fastapi import FastAPI

app = FastAPI(
    title="AWS CI/CD Demo API",
    description="FastAPI application deployed on AWS ECS",
    version="3.0.0"
)


# Endpoint 1: Home
@app.get("/")
def home():
    return {
        "message": "Welcome to AWS CI/CD Demo - Version 3.0",
        "application": "FastAPI",
        "version": "3.0"
    }


# Endpoint 2: Health Check
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "Application is running"
    }


# Endpoint 3: Application Version
@app.get("/version")
def version():
    return {
        "application": "FastAPI AWS CI/CD",
        "version": "3.0"
    }


# Endpoint 4: Sample ML Prediction
@app.get("/predict")
def predict():
    return {
        "prediction": "Low Risk",
        "confidence": 0.95,
        "model": "Credit Risk Model"
    }
