from fastapi import FastAPI

app = FastAPI(
    title="Microservicio de Multiplicación",
    docs_url="/multiplicacion/docs",
    openapi_url="/multiplicacion/openapi.json"
)

@app.get("/multiplicar")
def multiplicar(a: float, b: float):
    return {"resultado": a * b}