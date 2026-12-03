from app.models.evento import Evento
from app.models.participante import Participante


class Inscricao:
    def __init__(self, id: int | None, participante: Participante, evento: Evento):
        self._id = id
        self._participante = participante   
        self._evento = evento               

    @property
    def id(self) -> int | None:
        return self._id

    @property
    def participante(self) -> Participante:
        return self._participante

    @property
    def evento(self) -> Evento:
        return self._evento

    def valor(self) -> float:
        return self._participante.valor_inscricao()

    def to_dict(self) -> dict:
        return {
            'id': self._id,
            'participante_id': self._participante.id,
            'evento_id': self._evento.id,
            'valor': self.valor(),
        }