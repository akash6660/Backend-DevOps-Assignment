# AI Transaction Processing Pipeline

## Overview

The AI Transaction Processing Pipeline is a backend application built using FastAPI, PostgreSQL, Redis, Celery, and Gemini AI. The system allows users to upload transaction CSV files, process them asynchronously, detect anomalies, generate transaction summaries, and store results in a PostgreSQL database.

The application follows a scalable microservice-based architecture and uses Docker for containerized deployment.

---

## Features

* Upload transaction CSV files
* Asynchronous processing using Celery
* PostgreSQL database integration
* Redis message broker
* Transaction data cleaning
* Anomaly detection
* AI-powered transaction analysis using Gemini AI
* Dockerized deployment
* Interactive API documentation using Swagger UI

---

## Technology Stack

### Backend

* FastAPI
* Python 3.11

### Database

* PostgreSQL

### Background Processing

* Celery
* Redis

### AI Integration

* Google Gemini AI

### Containerization

* Docker
* Docker Compose

### ORM

* SQLAlchemy

---

## Project Structure

```text
backend-devops-assignment/
│
├── app/
│   ├── api/
│   │   └── jobs.py
│   │
│   ├── db/
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── schemas/
│   │   └── job.py
│   │
│   ├── services/
│   │   ├── cleaner.py
│   │   ├── anomaly.py
│   │   ├── summary.py
│   │   └── gemini.py
│   │
│   ├── tasks/
│   │   ├── celery_app.py
│   │   └── worker.py
│   │
│   └── main.py
│
├── sample_data/
│   └── transactions.csv
│
├── uploads/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env
```

---

## Architecture

```text
CSV Upload
     |
     v
 FastAPI API
     |
     v
 Celery Worker
     |
 -----------------------
 |                     |
 v                     v
PostgreSQL         Gemini AI
 |
 v
Processed Results
```

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd backend-devops-assignment
```

### Configure Environment Variables

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/transactions_db

REDIS_URL=redis://redis:6379/0

GEMINI_API_KEY=gemini key 
```

---

## Run Using Docker

Build and start all services:

```bash
docker compose up --build
```

Services Started:

* PostgreSQL
* Redis
* FastAPI
* Celery Worker

---

## API Documentation

Swagger UI:

```text
http://localhost:8000/docs
```

OpenAPI JSON:

```text
http://localhost:8000/openapi.json
```

---

## API Endpoints

### Health Check

```http
GET /health
```

### Home

```http
GET /
```

### Upload CSV

```http
POST /jobs/upload
```

Upload a CSV file containing transaction records.

### Get All Jobs

```http
GET /jobs
```

Returns all processing jobs.

### Get Job Status

```http
GET /jobs/{job_id}/status
```

Returns the current processing status of a job.

---

## Sample Workflow

1. Open Swagger UI.
2. Upload a CSV file.
3. A job is created with status PENDING.
4. Celery worker processes the file.
5. Transactions are stored in PostgreSQL.
6. Anomaly detection is performed.
7. Gemini AI generates insights.
8. Job status changes to COMPLETED.

---

## Database Tables

### jobs

Stores uploaded job information.

### transactions

Stores processed transaction records.

### job_summaries

Stores generated summaries and analytics.

---

## Docker Services

### PostgreSQL

Port:

```text
5432
```

### Redis

Port:

```text
6379
```

### FastAPI

Port:

```text
8000
```

### Celery Worker

Background processing service.

---

## Testing

Upload sample file:

```text
sample_data/transactions.csv
```

Verify:

```http
GET /jobs
```

and

```http
GET /jobs/{job_id}/status
```

---

## Future Improvements

* Frontend Dashboard
* Authentication and Authorization
* Email Notifications
* Advanced AI Analytics
* Real-time Monitoring
* Kubernetes Deployment
* CI/CD Pipeline

---

## Author

Aakash Kumar
Email - akashggps7255@gmail.com
contact - 9334492663

B.Tech Computer Science Engineering

Ajeenkya DY Patil University, Pune
