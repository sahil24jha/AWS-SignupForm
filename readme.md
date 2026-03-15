Signup-Form using Docker

A full-stack Signup Form application built using:
Frontend: Node.js + Express
Backend: Python + Flask
Containerization: Docker
Orchestration: Docker Compose
The application allows users to submit signup data from the frontend, which is processed and stored by the backend.

📁 Project Structure
Signup-Form/
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── app.js
│   ├── package.json
│   └── Dockerfile
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
└── docker-compose.yml
🚀 Features

Form submission from frontend
REST API built with Flask
JSON data storage (users.json)
Dockerized frontend and backend
Service-to-service communication using Docker network


⚙️ Environment Requirements
Docker installed
Docker Compose installed
Node.js (if running locally without Docker)
Python 3.x (if running locally without Docker)


📦 Tech Stack
Layer	Technology
Frontend	Node.js, Express
Backend	Flask
Runtime	Docker
Networking	Docker Bridge Network

👨‍💻 Author
Sahil Jha