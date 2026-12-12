# Importar o FastAPI:
from fastapi import FastAPI, status, HTTPException, Header, Depends
from pydantic import BaseModel
from enum import Enum
import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("fastapi")

logger.info("Informações: Esta é uma mensagem de informação.")
logger.warning("Atenção: Esta é uma mensagem de aviso!")
logger.error("Erro: Ocorreu um erro na aplicação!")
logger.debug("Depuração: Informações detalhadas para depuração.")
logger.critical("Crítico: Um problema crítico ocorreu na aplicação.")

API_TOKEN = "123"


def common_api_token(api_token: str):
    logger.info(f"Verificando o token de API: {api_token}")
    if api_token != API_TOKEN:
        logger.warning("Tentativa de acesso com token inválido.")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido"
        )
    logger.info(f"Token de API válido: {api_token}")
    return {"api_token": api_token}


app = FastAPI(
    dependencies=[Depends(common_api_token)],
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


class TipoOperacao(str, Enum):
    soma = "soma"
    subtracao = "subtracao"
    multiplicacao = "multiplicacao"
    divisao = "divisao"


# Passando o número 1 e 2 no corpo da requisição em formato json


class Numeros(BaseModel):
    numero1: int
    numero2: int


class Resultado(BaseModel):
    resultado: int


# Criar o primeiro endpoint:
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
    deprecated=True,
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
    tags=["Operações matemáticas"],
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
    status_code=status.HTTP_200_OK,
)
def soma_formato3(numeros: Numeros):

    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}


@app.post(
    path="/divisao/v1",
    summary="Divide dois números inteiros",
    description="Recebe dois números inteiros e retorna a divisão",
    tags=["Operações matemáticas"],
    response_model=Resultado,
    status_code=status.HTTP_200_OK,
)
def divisao(numeros: Numeros):
    if numeros.numero2 == 0:
        raise HTTPException(status_code=400, detail="Divisão por zero")
    return {"resultado": numeros.numero1 / numeros.numero2}


@app.post(
    "/operacao_matematica/v1",
    tags=["Operações matemáticas"],
    response_model=Resultado,
    status_code=status.HTTP_200_OK,
)
def operacao_matematica(numeros: Numeros, operacao: TipoOperacao):
    if operacao == TipoOperacao.soma:
        resultado = numeros.numero1 + numeros.numero2
    elif operacao == TipoOperacao.subtracao:
        resultado = numeros.numero1 - numeros.numero2
    elif operacao == TipoOperacao.multiplicacao:
        resultado = numeros.numero1 * numeros.numero2
    elif operacao == TipoOperacao.divisao:
        resultado = numeros.numero1 / numeros.numero2
    return {"resultado": resultado}
