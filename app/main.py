from fastapi import FastAPI

app = FastAPI(
    title="Asistente IA Café Media Luna",
    version="1.0"
)

@app.get("/")
def inicio():
    return {
        "empresa": "Café Media Luna Filandia",
        "estado": "Activo",
        "mensaje": "El asistente está funcionando."
    }
