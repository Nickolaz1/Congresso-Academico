from fastapi import APIRouter, Depends, Request, status

from app.controllers.evento_controller import EventoController
from app.routes.schemas import EventoCreate


router = APIRouter(tags=["Eventos"])


def obter_controller(request: Request) -> EventoController:
    return request.app.state.evento_controller


@router.post("/eventos", status_code=status.HTTP_201_CREATED)
def criar_evento(
    dados: EventoCreate,
    controller: EventoController = Depends(obter_controller),
) -> dict:
    return controller.criar(dados.model_dump())


@router.get("/eventos")
def listar_eventos(
    controller: EventoController = Depends(obter_controller),
) -> list[dict]:
    return controller.listar()
