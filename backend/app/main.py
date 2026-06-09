from fastapi import FastAPI

app = FastAPI(
    title="Vectrion Technologies API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "company": "Vectrion Technologies",
        "status": "API Running"
    }