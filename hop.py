from fastapi import FastAPI
app = FastAPI()

gastos = [
    {"id": 1, "descrição": "Lanche na rua", "valor": 18.50},
    {"id": 2, "descrição": "Passagem de ônibus", "valor": 4.50},
    {"id": 3, "descrição": "Suplemento / mercado", "valor": 85.00},
]

@app.get("/")
def inicio():
    return {"mensagem": "API de gastos ativa"}

@app.get("/gastos")
def listar_gastos():
    return gastos
   