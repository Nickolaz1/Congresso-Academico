from app.data.repositorio import Repositorio
from app.models.evento import Evento
from app.models.excecoes import NaoEncontradoError


class EventoController:
    def __init__(self, repo: Repositorio) -> None:
        self._repo = repo

    def criar(self, dados: dict) -> dict:
        evento = Evento(
            None,
            dados["nome"],
            dados["data"],
            dados["vagas"],
        )
        return self._repo.salvar(evento.to_dict())

    def listar(self) -> list[dict]:
        return [
            Evento(
                registro.get("id"),
                registro["nome"],
                registro["data"],
                registro["vagas"],
            ).to_dict()
            for registro in self._repo.listar()
        ]

    def buscar(self, id: int) -> dict:
        registro = self._repo.buscar_por_id(id)
        if registro is None:
            raise NaoEncontradoError(f"Evento com id {id} não encontrado.")
        return Evento(
            registro.get("id"),
            registro["nome"],
            registro["data"],
            registro["vagas"],
        ).to_dict()
