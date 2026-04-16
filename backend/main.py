from fastapi import FastAPI

app = FastAPI(title="MindMatch AI Backend")

@app.get("/health")
def health_check():
    return {"status": "healthy"}
