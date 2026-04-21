# 🚀 Docker Compose 2-Tier Application

## 📌 Project Overview

This project demonstrates a **2-tier architecture** using Docker Compose, where multiple containers work together to simulate a real-world application.

It includes:
- A **frontend reverse proxy** using :contentReference[oaicite:0]{index=0}  
- A **custom backend application** built with Python  
- **Persistent logging** using Docker volumes  

---

## 🧠 Architecture


User → Nginx (Frontend) → Python Backend → Logs (Volume)


---

## 🛠️ Tech Stack

- Docker  
- Docker Compose  
- :contentReference[oaicite:1]{index=1}  
- Python (HTTP Server)  
- Linux  

---

## 📁 Project Structure


.
├── backend/
│ ├── app.py
│ └── Dockerfile
├── nginx/
│ └── default.conf
├── logs/
├── docker-compose.yml
└── .gitignore


---

## ⚙️ How It Works

1. User sends request to:

http://localhost:8080


2. Nginx (frontend):
- Receives request
- Forwards to backend service

3. Backend:
- Processes request
- Sends response
- Writes logs to `/logs/app.log`

4. Logs are stored on host using volumes

---

## 🚀 Getting Started

### 🔹 Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/docker-compose-2tier-app.git
cd docker-compose-2tier-app
🔹 Run Application
docker-compose up -d --build
🔹 Access Application

Open in browser:

http://localhost:8080
🧪 Verify Logging
cat logs/app.log

You should see:
Request received
Request received

💥 Key Features
Multi-container application using Docker Compose
Reverse proxy implementation
Container-to-container communication
Persistent storage using volumes
Beginner-friendly microservice architecture

🧠 Key Learnings
Docker Compose for orchestration
YAML-based configuration
Networking between containers
Debugging using container logs
Real-world request flow

⚠️ Challenges Faced
Nginx configuration errors
Container exit debugging
Volume mounting issues
Service communication troubleshooting

🎯 Future Enhancements
Add load balancing (multiple backend containers)
Convert to 3-tier architecture (add database)
Implement REST API endpoints
Add monitoring & logging tools

🤝 Connect With Me

Vishal Sharma
DevOps Enthusiast | AWS Certified | Linux | Docker | CI/CD

⭐ Support
If you like this project, consider giving it a ⭐ on GitHub!


-
