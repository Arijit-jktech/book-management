# Running & Deploying GenAI application

This document explains how to run the application locally for development.

---
## Prerequisites

### 1. Make sure the following tools are installed:

- Python 
- Docker
- Git
- Postgres

### 2. Setting up LLM locally 

- Download any llm for running locally in this project i have used Ollama2.
- Pull ollama image and run the container using below:
  `docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama`
- Pull Open web UI image for downlading desired model and running locally. 
  `docker pull ghcr.io/open-webui/open-webui:main`
- Model used in this project for prompts `llama2:latest`
- Test model locally using interface provided by Open web UI

---
## Build using docker image

- Run this command and wait for container to be up : `docker-compose up --build`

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
DB_USER = "postgres"
DB_PASSWORD = "admin"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "books_collection"

# Construct the DATABASE_URL
DATABASE_URL = f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

### 5. Configure Environment Variables

- DATABASE_URL = postgresql+asyncpg://postgres:admin@localhost:5432/books_collection
- SECRET_KEY = '77407c7339a6c00544e51af1101c4abb4aea2a31157ca5f7dfd87da02a628107'

### 6. Start application

- `uvicorn app.main:app --reload`
- Once the code starts running hit the local host URL `http://127.0.0.1:8000/docs`
- As authentication is enabled, Please create user first with desired credentials.
- Then on documentation page, click on `Lock icon` on top right and enter username and password to authorize.
- Once authorized, you can proceed to use the API. 


