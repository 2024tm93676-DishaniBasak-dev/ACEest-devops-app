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
"members": ["John", "Alice", "David"]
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

The project uses Jenkins to automate the following tasks:

1. Pull code from GitHub repository
2. Install dependencies
3. Run automated tests using Pytest
4. Build Docker image

Pipeline Flow:


GitHub → Jenkins → Pytest → Docker Build


---

## Author

Dishani Basak