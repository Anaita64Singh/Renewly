from fastapi import FastAPI
app=FastAPI(
    title="Renewly API",
    description="Your personal subscription and renewal management platorm",
    version="1.0.0"
)
@app.get("/")
def home():
    return{
        "message": "Welcome to Renewly!",
        "status": "running"
    }
@app.get("/health")
def health_check():
    return{
        "status": "healthy"
    }