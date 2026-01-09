# Running & Deploying GenAI application

This document explains how to run the application locally for development.

---
## Prerequisites

### 1. Make sure the following tools are installed:

- Python 
- Docker
- Git
- Postgres

### 2. Build using docker image

- Run this command and wait for container to be up : `docker-compose up --build`
- Container is running hit the local host URL `http://localhost:8000/docs`
- As authentication is enabled, Please create user first with desired credentials.
- Then on documentation page, click on `Lock icon` on top right and enter username and password to authorize.
- Once authorized, you can proceed to use the API. 

> [!NOTE]
> While running container FastAPI and Postgres is containerized to show the endpoints. Integrating llamma 2 will create too much heavy image with is hanging the current hardware used. 
> To check complete integration, FastAPI needs to be runned locally with LLM configured in system.


### 3. Setting up LLM locally 

- Download any llm for running locally in this project i have used Ollama2.
- Pull ollama image and run the container using below:
  `docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama`
- Pull Open web UI image for downlading desired model and running locally. 
  `docker pull ghcr.io/open-webui/open-webui:main`
- Model used in this project for prompts `llama2:latest`
- Test model locally using interface provided by Open web UI

---

## Running code locally 

### 1. Clone the Repository

- `git clone https://github.com/panky96/book-management.git`

- [GitHub](https://github.com/panky96/book-management.git)

### 2. Create Virtual Environment

- `python -m venv venv`
- `venv\Scripts\activate`

### 3. Install Dependencies

- `pip install -r requirements.txt`

### 4. Create local Postgres database with below details or modify Database URL according to your local setup:

# Individual variables
DB_USER = "admin"
DB_PASSWORD = "Password123"
DB_HOST = "postgres"
DB_PORT = 5432
DB_NAME = "books_collection"

### 5. Configure Environment Variables

- DATABASE_URL by adding varibles are above.
- SECRET_KEY = '77407c7339a6c00544e51af1101c4abb4aea2a31157ca5f7dfd87da02a628107'

### 6. Start application

- `uvicorn app.main:app --reload`
- Once the code starts running hit the local host URL `http://127.0.0.1:8000/docs`
- As authentication is enabled, Please create user first with desired credentials.
- Then on documentation page, click on `Lock icon` on top right and enter username and password to authorize.
- Once authorized, you can proceed to use the API. 


