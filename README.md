# AS9 Flask Backend Application

This project is a REST API backend application built using **Python Flask**.

The backend provides APIs consumed by the Express frontend application.

---

# Architecture

```
User Browser
      |
      |
      v
Express Frontend
(Node.js + Express)
Port: 3000
      |
      |
      | HTTP API Request
      |
      v
Flask Backend
(Python Flask)
Port: 5000
      |
      |
      v
JSON Response
```

---

# Technology Stack

- Python
- Flask
- Flask-CORS
- Gunicorn
- REST API
- Git
- PM2
- Jenkins CI/CD
- AWS EC2

---

# Project Structure

```
as9-flask-backend
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── Jenkinsfile
```

---

# Features

- REST API development using Flask
- CORS enabled for frontend communication
- JSON API responses
- User data API example
- Ready for AWS EC2 deployment
- Jenkins CI/CD integration

---

# Prerequisites

Required:

- Python >= 3.10
- pip
- virtual environment

Check:

```bash
python --version

pip --version
```

---

# Installation

Clone repository:

```bash
git clone https://github.com/<username>/as9-flask-backend.git

cd as9-flask-backend
```

---

# Create Virtual Environment

Create:

```bash
python3 -m venv venv
```

Activate:

Linux/Mac:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Configuration

Create `.env` file:

```
FLASK_ENV=development
PORT=5000
```

---

# Run Application Locally

Start Flask:

```bash
python app.py
```

Application runs:

```
http://localhost:5000
```

---

# API Endpoints

## Health Check

Request:

```
GET /
```

Response:

```json
{
 "application":"Flask Backend",
 "status":"Running",
 "port":5000
}
```

---

## Message API

Request:

```
GET /api/message
```

Response:

```json
{
 "message":"Hello from Flask Backend API"
}
```

---

## Users API

Request:

```
GET /api/users
```

Response:

```json
[
 {
  "id":1,
  "name":"Ravinder",
  "role":"Principal Engineer"
 },
 {
  "id":2,
  "name":"John",
  "role":"Developer"
 }
]
```

---

# Deployment on AWS EC2

## Install Python

```bash
sudo apt update

sudo apt install python3 python3-pip python3-venv -y
```

---

## Clone Repository

```bash
git clone https://github.com/<username>/as9-flask-backend.git

cd as9-flask-backend
```

---

## Setup Virtual Environment

```bash
python3 -m venv venv

source venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

---

# Running With PM2

Install PM2:

```bash
sudo npm install pm2 -g
```

Start Flask:

```bash
pm2 start app.py \
--name flask-backend \
--interpreter ./venv/bin/python
```

Check:

```bash
pm2 list
```

Expected:

```
flask-backend    online
```

Save:

```bash
pm2 save

pm2 startup
```

---

# CI/CD Pipeline Using Jenkins

Deployment workflow:

```
Developer
    |
    |
Git Push
    |
    |
GitHub Repository
    |
    |
Webhook
    |
    |
Jenkins
    |
    |
Install Dependencies
    |
    |
Restart Flask Application
```

---

# Jenkins Pipeline Steps

The Jenkins pipeline performs:

1. Pull latest code from GitHub
2. Create/update Python environment
3. Install dependencies
4. Restart Flask application using PM2


---

# Jenkinsfile Example

```groovy
pipeline {

    agent any


    stages {


        stage('Clone Code') {

            steps {

                git 'https://github.com/<username>/as9-flask-backend.git'

            }

        }


        stage('Install Dependencies') {

            steps {

                sh '''
                python3 -m venv venv
                source venv/bin/activate
                pip install -r requirements.txt
                '''

            }

        }


        stage('Deploy') {

            steps {

                sh '''

                pm2 restart flask-backend || \
                pm2 start app.py \
                --name flask-backend \
                --interpreter ./venv/bin/python

                '''

            }

        }

    }

}
```

---

# Frontend Integration

Express frontend consumes Flask APIs:

Example:

```
Frontend
http://localhost:3000

calls

Backend API
http://localhost:5000/api/users
```

---

# Production URLs

Frontend:

```
http://<EC2_PUBLIC_IP>:3000
```

Backend:

```
http://<EC2_PUBLIC_IP>:5000
```

---

# Security Notes

- `.env` files are not committed.
- Secrets should be managed through Jenkins environment variables.
- CORS is enabled only for frontend communication.

---

# Author

Ravinder Kumar

AS9 DevOps CI/CD Assignment