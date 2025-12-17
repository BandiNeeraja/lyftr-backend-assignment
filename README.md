# 🚀 Lyftr AI – Backend Assignment
## Secure Webhook & Message Analytics Service

---

## 🧩 Project Overview 

This project is a backend service that securely receives inbound messages (similar to WhatsApp webhooks), stores them exactly once, and provides APIs for message listing, analytics, health checks, and monitoring.

The solution is designed like a real production backend, focusing on security, reliability, clean structure, and ease of deployment.

---

## 🎯 What This Project Does

✔ Securely ingests webhook messages  
✔ Prevents duplicate message insertion (idempotency)  
✔ Stores data using SQLite (as required)  
✔ Provides paginated and filterable message APIs  
✔ Exposes analytics and statistics endpoints  
✔ Includes health checks and monitoring metrics  
✔ Fully containerized using Docker  

---

## 🛠️ Technologies Used

Backend Framework: FastAPI (Python)  
Database: SQLite  
Security: HMAC-SHA256  
Containerization: Docker & Docker Compose  
Monitoring: Prometheus-style metrics  
Logging: Structured JSON logs  

---

## 🏗️ High-Level Architecture

Client / Webhook Sender  
↓  
FastAPI Backend  
• HMAC Signature Validation  
• Message Storage (SQLite)  
• Analytics & Queries  
• Health Checks  
• Monitoring & Logs  

---

## 📁 Project Structure

lyftr-backend-assignment/  
├── app/  
│   ├── main.py            (Application entry point)  
│   ├── config.py          (Environment configuration)  
│   ├── models.py          (Database initialization)  
│   ├── storage.py         (Database operations)  
│   ├── schemas.py         (Input validation)  
│   ├── logging_utils.py   (Structured JSON logging)  
│   └── metrics.py         (Prometheus metrics)  
├── Dockerfile  
├── docker-compose.yml  
├── Makefile  
├── requirements.txt  
└── README.md  

---

## 🔐 Security & Reliability

Secure Webhook Validation  
Each webhook request is verified using HMAC-SHA256 computed over the raw request body. Requests with invalid or missing signatures are rejected immediately.

Idempotent Processing  
Each message contains a unique message_id, enforced as a primary key in the database. Duplicate webhook calls return success without inserting duplicate records.

---

## 📬 API Overview

POST /webhook  
Securely receives inbound messages.  
• Validates request payload  
• Verifies HMAC signature  
• Enforces idempotency  

Response:  
{ "status": "ok" }

---

GET /messages  
Returns stored messages with pagination, filters, and deterministic ordering.

---

GET /stats  
Provides message analytics including total messages, unique senders, top senders, and first/last message timestamps.

---

Health & Monitoring Endpoints  
/health/live   → Confirms service is running  
/health/ready  → Confirms database and configuration readiness  
/metrics       → Prometheus-style monitoring metrics  

---

## 📊 Logging & Monitoring

Structured JSON logging is implemented for every request, including request ID, HTTP method, path, status code, and latency.

Prometheus-compatible metrics expose HTTP request counts, webhook processing outcomes, and latency measurements.

---

## ⚙️ Configuration & Constraints Compliance

This project strictly follows all assignment constraints.

✔ SQLite only  
✔ No external services (no Redis, no Postgres)  
✔ All configuration via environment variables  
✔ Fully Dockerized  
✔ Runs under the provided evaluation script  

---

## ▶️ How to Run (Evaluation Compatible)

Using Docker (recommended):

make up

Application runs at:  
http://localhost:8000  

Stop the service:  
make down  

View logs:  
make logs  

---

## 🧪 Setup Used

VS Code + Python + Docker + occasional ChatGPT prompts

AI tools were used responsibly for design discussion and documentation clarity, while all implementation and verification were done manually.

---

## 🏁 Final Note

This project demonstrates strong backend engineering fundamentals, strict adherence to specifications, production-style system design, and clean, review-friendly code.

It is intentionally designed to be easy to evaluate, easy to understand, and reliable in execution.

Thank you for reviewing this assignment.
