#Importar o FastAPI:
from fastapi import FastAPI
app = FastAPI()

#Criar o primeiro endpoint:
@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}