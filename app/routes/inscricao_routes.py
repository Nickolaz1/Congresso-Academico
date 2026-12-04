from fastapi import APIRouter, Depends, Request, status

from app.controllers.inscricao_controller import InscricaoController
from app.routes.schemas import InscricaoCreate


router = APIRouter(tags=["Inscrições"])


def obter_controller(request: Request) -> InscricaoController:
    return request.app.state.inscricao_controller


@router.post("/inscricoes", status_code=status.HTTP_201_CREATED)
def criar_inscricao(
    dados: InscricaoCreate,
    controller: InscricaoController = Depends(obter_controller),
) -> dict:
    return controller.criar(dados.participante_id, dados.evento_id)


@router.get("/eventos/{id}/arrecadacao")
def arrecadacao_evento(
    id: int,
    controller: InscricaoController = Depends(obter_controller),
) -> dict:
    return controller.arrecadacao_evento(id)
