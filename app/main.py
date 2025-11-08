from fastapi import FastAPI

app = FastAPI(title="AI Self-Healing Infrastructure")

@app.get("/")
def root():
    return {"message": "Self-Healing Infra API is running 🚀"}
