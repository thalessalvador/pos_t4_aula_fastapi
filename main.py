#Importar o FastAPI:
from fastapi import FastAPI,status, HTTPException
from pydantic import BaseModel
app = FastAPI(

    title="API da aula",
    summary="API desenvolvida na disciplina de Construção de APIs para IA",
    version="0.1",
    contact={
    "name": "Thales Salvador",
    "url": "https://github.com/thalessalvador/",
    "email": "thales@interagi.com.br",
    },
    license_info={
    "name": "Apache 2.0",
    "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },

)



# Passando o número 1 e 2 no corpo da requisição em formato json

class Numeros(BaseModel):
    numero1: int
    numero2: int
    
class Resultado(BaseModel):
    resultado: int

#Criar o primeiro endpoint:
@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}

# Soma Formato 1 - Passando os números na URL
# http://127.0.0.1:8000/soma/3/12
@app.get(
    path="/soma/v1/{numero1}/{numero2}",
    summary="Soma dois números inteiros",
    description="Recebe dois números inteiros e retorna a soma",
    tags=["Operações matemáticas"],
    deprecated=True
)
def soma(num1: int, num2: int):
    resultado = num1 + num2
    return {"resultado": resultado} 


# Passando o número 1 e 2 no corpo da requisição
# http://127.0.0.1:8000/soma_formato2?numero1=3&numero2=12
@app.post(
    path="/soma/v2",
    summary="Soma dois números inteiros",
    description="Recebe dois números inteiros e retorna a soma",
    tags=["Operações matemáticas"]
)
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Passando o número 1 e 2 no corpo da requisição em formato json
# http://127.0.0.1:8000/soma_formato3
@app.post(
    path="/soma/v3",
    summary="Soma dois números inteiros",
    description="Recebe dois números inteiros e retorna a soma",
    tags=["Operações matemáticas"],
    response_model=Resultado,
    status_code=status.HTTP_200_OK
)
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}


@app.post(
    path="/divisao",
    summary="Divide dois números inteiros",
    description="Recebe dois números inteiros e retorna a divisão",
    tags=["Operações matemáticas"],
    response_model=Resultado,
    status_code=status.HTTP_200_OK
)
def divisao(numeros: Numeros):
    if numeros.numero2 == 0:
        raise HTTPException(status_code=400, detail="Divisão por zero")
    return {"resultado": numeros.numero1 / numeros.numero2}