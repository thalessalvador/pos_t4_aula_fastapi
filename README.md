# API da aula de FastAPI

Aplicação de exemplo da disciplina de Construção de APIs para IA. Ela expõe uma rota de teste e rotas para operações matemáticas. Os comandos abaixo usam PowerShell no Windows.

## Preparar o ambiente

Com o Git instalado, clone o projeto e entre na pasta que contém `main.py` e `pyproject.toml`. Se você já tem uma cópia, abra o PowerShell nessa pasta.

```powershell
git clone https://github.com/thalessalvador/pos_t4_aula_fastapi.git
cd pos_t4_aula_fastapi
```

O projeto usa Python 3.13 e o gerenciador de pacotes `uv`. Se o comando `uv --version` não for reconhecido, instale o uv e reabra o PowerShell.

```powershell
winget install --id astral-sh.uv -e
```

Na pasta do projeto, execute os comandos abaixo. O primeiro disponibiliza o Python 3.13. O segundo cria a pasta `.venv` e instala as versões das bibliotecas registradas em `uv.lock`, incluindo FastAPI e Uvicorn.

```powershell
uv python install 3.13
uv sync --locked
```

## Configuração e token

A aplicação roda sem arquivo `.env`. O token de exemplo está definido na constante `API_TOKEN` de `main.py` e tem o valor `123`. As rotas recebem esse valor no parâmetro de consulta `api_token`, como em `/teste?api_token=123`.

## Executar localmente

Na raiz do projeto, inicie o servidor de desenvolvimento. O comando usa o Python da própria `.venv` e recarrega a aplicação quando você salva `main.py`. A opção `--reload-exclude` recebe o caminho completo do ambiente virtual para evitar reinícios causados por alterações nas bibliotecas.

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --reload-exclude (Resolve-Path .venv).Path
```

Aguarde a mensagem `Application startup complete`. O código da aula também imprime exemplos de logs `WARNING`, `ERROR` e `CRITICAL` durante a inicialização.

## Verificar se a API está funcionando

Com o servidor em execução, abra outro PowerShell e faça uma requisição.

```powershell
Invoke-RestMethod 'http://127.0.0.1:8000/teste?api_token=123'
```

A resposta esperada é HTTP 200, com o campo `mensagem` igual a `Hello World`. Um token incorreto retorna HTTP 401. Omitir o parâmetro obrigatório `api_token` retorna HTTP 422.

Para experimentar uma operação pelo navegador, abra o [Swagger UI](http://127.0.0.1:8000/docs). Expanda `POST /soma/v3`, clique em **Try it out**, preencha `api_token` com `123` e use o corpo `{"numero1": 3, "numero2": 12}`. Ao clicar em **Execute**, a resposta esperada é `{"resultado": 15}`.

Para encerrar o servidor, pressione **Ctrl+C** no terminal em que ele está rodando.
