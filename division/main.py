from fastapi import FastAPI

app = FastAPI(
    title="Microservicio de División",
    docs_url="/division/docs",
    openapi_url="/division/openapi.json"
)

@app.get("/dividir")
def dividir(a: float, b: float):
    return {"resultado": a / b}