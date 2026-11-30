@'
# FastAPI AWS CI/CD Demo

A demonstration project for deploying a Python FastAPI application
on AWS using Docker, Amazon ECR, Amazon ECS Fargate and an
Application Load Balancer.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Docker
- Git and GitHub
- Amazon ECR
- Amazon ECS Fargate
- Application Load Balancer
- AWS CodeBuild and CodePipeline (planned)

## Project Structure

    CICD/
    ├── app/
    │   └── main.py
    ├── Dockerfile
    ├── requirements.txt
    ├── test_api.py
    ├── task-definition.json
    ├── .gitignore
    └── README.md

## API Endpoints

| Endpoint | Purpose |
|---|---|
| / | Application welcome message |
| /health | Health check |
| /version | Application version |
| /predict | Prediction endpoint |

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Start the application:

    uvicorn app.main:app --reload

Open Swagger UI:

    http://localhost:8000/docs

## Run with Docker

Build the image:

    docker build -t fastapi-aws-demo:v .

Run the container:

    docker run -d -p 8000:8000 --name fastapi-demo fastapi-aws-demo:v

## AWS Deployment Architecture

Developer
    |
    v
GitHub
    |
    v
AWS CodeBuild
    |
    v
Amazon ECR
    |
    v
Amazon ECS Fargate
    |
    v
Application Load Balancer
    |
    v
FastAPI Application

## Deployment Status

- [x] FastAPI application developed
- [x] Docker image created
- [x] Image pushed to Amazon ECR
- [x] ECS Fargate service deployed
- [x] Application Load Balancer configured
- [x] GitHub repository created
- [ ] AWS CodeBuild integration
- [ ] AWS CodePipeline integration
- [ ] Automated deployment validation

## Repository

https://github.com/MaheshG0704/fastapi-aws-cicd-demo
'@ | Set-Content -Encoding utf8 README.md