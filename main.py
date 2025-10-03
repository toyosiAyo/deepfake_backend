from fastapi import FastAPI

app = FastAPI(title="DeepFakeBackend", version="1.0.0")


@app.get("/")
async def read_root():
    return {"message": "Hello!"}
