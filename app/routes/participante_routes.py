from fastapi import APIRouter, Depends, Request, Response, status

from app.controllers.participante_controller import ParticipanteController
from app.routes.schemas import ParticipanteCreate, ParticipanteUpdate


router = APIRouter(tags=["Participantes"])


def obter_controller(request: Request) -> ParticipanteController:
    return request.app.state.participante_controller


@router.post(
    "/participantes",
    status_code=status.HTTP_201_CREATED,
)
def criar_participante(
    dados: ParticipanteCreate,
    controller: ParticipanteController = Depends(obter_controller),
) -> dict:
    return controller.criar(dados.model_dump())


@router.get("/participantes")
def listar_participantes(
    tipo: str | None = None,
    controller: ParticipanteController = Depends(obter_controller),
) -> list[dict]:
    return controller.listar(tipo)


@router.get("/participantes/{id}")
def buscar_participante(
    id: int,
    controller: ParticipanteController = Depends(obter_controller),
) -> dict:
    return controller.buscar(id)


@router.patch("/participantes/{id}")
def atualizar_participante(
    id: int,
    dados: ParticipanteUpdate,
    controller: ParticipanteController = Depends(obter_controller),
) -> dict:
    return controller.atualizar(id, dados.model_dump(exclude_unset=True))


@router.delete(
    "/participantes/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remover_participante(
    id: int,
    controller: ParticipanteController = Depends(obter_controller),
) -> Response:
    controller.remover(id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
