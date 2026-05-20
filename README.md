# DevOps Assignment

## Project Overview

This project exposes a Flask-based inference API as a Docker container.

The API accepts JSON input and returns the processed result in uppercase.

---

# Architecture Diagram

text
                Internet
                    |
            API Gateway / Flask API
                    |
          --------------------
          |                  |
       Worker 1          Worker 2
          |                  |
         Private Subnet / Internal Network


---

# Run Locally

bash
python app.py


---

# Build Docker Image

bash
docker build -t devops-assignment-api .


---

# Run Docker Container

bash
docker run -p 5000:5000 devops-assignment-api


---

# Run with Docker Compose

bash
docker compose up


---

# Test API

bash
curl -X POST http://127.0.0.1:5000/infer -H "Content-Type: application/json" -d "{\"text\":\"hello world\"}"


---

# Sample Request

json
{
  "text": "hello world"
}


# Sample Response

json
{
  "input": "hello world",
  "result": "HELLO WORLD"
}


---

# Redeploy Instructions

1. Install Docker Desktop
2. Clone the repository
3. Run:

bash
docker compose up --build


4. Test using curl command

---

# Production Improvements

Before production deployment:

- Use HTTPS
- Add authentication
- Replace Flask development server with Gunicorn
- Add monitoring and logging
- Restrict firewall rules
- Use Kubernetes for orchestration

---

# Scaling for Large Models

If the model becomes 100x larger:

- Use GPU instances
- Add load balancers
- Use Kubernetes autoscaling
- Separate API and worker nodes
- Use distributed inference architecture


## Tech Stack

- Python
- Flask
- Docker
- Docker Compose
- Terraform

## Infrastructure as Code

Terraform configuration is available inside the infra/ directory.