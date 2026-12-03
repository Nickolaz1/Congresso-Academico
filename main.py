from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.models.excecoes import (
    ConflitoError,
    DadoInvalidoError,
    NaoEncontradoError,
)

app = FastAPI(
    title="API Congresso Acadêmico",
    description="Sistema Orientado a Objetos para gerenciamento de Congresso Acadêmico.",
    version="1.0.0",
)


@app.exception_handler(NaoEncontradoError)
async def nao_encontrado_handler(
    request: Request, exc: NaoEncontradoError
) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(ConflitoError)
async def conflito_handler(request: Request, exc: ConflitoError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.exception_handler(DadoInvalidoError)
async def dado_invalido_handler(
    request: Request, exc: DadoInvalidoError
) -> JSONResponse:
    return JSONResponse(status_code=422, content={"detail": str(exc)})
