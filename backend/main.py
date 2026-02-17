from fastapi import FastAPI #UploadFile, File
from routes import resume

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "SoulMatch API is running"
    }

