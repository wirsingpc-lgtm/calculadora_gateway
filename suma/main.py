from fastapi import FastAPI

app = FastAPI(
    title="Microservicio de Suma",
    docs_url="/suma/docs",
    openapi_url="/suma/openapi.json"
)

@app.get("/sumar")
def sumar(a: float, b: float):
    return {"resultado": a + b}