from fastapi import FastAPI

app = FastAPI(title="TrainIQ AI")

@app.get("/health")
def health():
    return {"status": "ok"}