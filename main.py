
from fastapi import FastAPI

app = FastAPI(
    title="My First Public API",
    description="My Python API hosted on Vercel"
)

@app.get("/")
def home():
    return {
        "message": "Hello! My API is live on Vercel."
    }

@app.get("/content")
def get_content():
    return {
        "title": "My AI Dashboard",
        "content": "This is my first publicly accessible API."
    }
