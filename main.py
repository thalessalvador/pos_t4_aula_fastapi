#Importar o FastAPI:
from fastapi import FastAPI
app = FastAPI()

#Criar o primeiro endpoint:
@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}

# Soma Formato 1 - Passando os números na URL
# http://127.0.0.1:8000/soma/3/12
@app.get("/soma/{num1}/{num2}")
def soma(num1: int, num2: int):
    resultado = num1 + num2
    return {"resultado": resultado} 


# Passando o número 1 e 2 no corpo da requisição
# http://127.0.0.1:8000/soma_formato2?numero1=3&numero2=12
@app.post("/soma_formato2")
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Passando o número 1 e 2 no corpo da requisição
from pydantic import BaseModel
class Numeros(BaseModel):
    numero1: int
    numero2: int

@app.post("/soma_formato3")
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}