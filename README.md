# ACEest DevOps Gym Management App

## Project Overview
This project demonstrates a simple DevOps pipeline using a Flask application.  
The application simulates a basic gym management API with endpoints to retrieve members and classes.

The project integrates several DevOps tools to automate testing, building, and deployment processes.

---

## Technologies Used

- Python
- Flask
- Pytest
- Git & GitHub
- Docker
- Jenkins
- GitHub Actions (CI)

---

## Project Structure


gym-devops-app
│
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── README.md
└── .github
└── workflows
└── main.yml


---

## Application Endpoints

| Endpoint | Description |
|--------|-------------|
| `/` | Home page |
| `/members` | List gym members |
| `/classes` | List gym classes |

Example response:


{
"members": ["Akansha", "Ramya", "John", "Bikash", "Rama"]
}


---

## Setup Instructions

### 1. Clone the Repository


git clone https://github.com/2024tm93676-DishaniBasak-dev/ACEest-devops-app

cd ACEest-devops-app


---

### 2. Create Virtual Environment


python3 -m venv venv
source venv/bin/activate


---

### 3. Install Dependencies


pip install -r requirements.txt


---

### 4. Run the Application


python app.py


Open in browser:


http://localhost:5001


---

## Running Tests


pytest


Expected output:


3 passed


---

## Docker Setup

Build Docker image:


docker build -t gym-app .


Run container:


docker run -p 5001:5001 gym-app


Open:


http://localhost:5001


---

## CI/CD Pipeline

The project implements an automated CI/CD workflow using **GitHub Actions and Jenkins**.

### Pipeline Steps

1. Developer pushes code to GitHub.
2. GitHub Actions automatically triggers the CI pipeline.
3. The pipeline installs dependencies and runs **Pytest** to validate the application.
4. A **Docker image** is built to containerize the application.
5. Jenkins pulls the latest code from GitHub and performs the build verification.

### Pipeline Flow

Developer → GitHub → GitHub Actions → Run Pytest Tests → Build Docker Image → Jenkins Build


---

## Author

Dishani Basak