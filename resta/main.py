from fastapi import FastAPI

app = FastAPI(
    title="Microservicio de Resta",
    docs_url="/resta/docs",
    openapi_url="/resta/openapi.json"
)

@app.get("/restar")
def restar(a: float, b: float):
    return {"resultado": a - b}