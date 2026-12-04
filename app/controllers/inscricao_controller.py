from app.data.repositorio import Repositorio
from app.models.evento import Evento
from app.models.excecoes import ConflitoError, NaoEncontradoError
from app.models.inscricao import Inscricao
from app.models.participante import criar_participante


class InscricaoController:
    def __init__(
        self,
        repo_inscricoes: Repositorio,
        repo_participantes: Repositorio,
        repo_eventos: Repositorio,
    ) -> None:
        self._repo_inscricoes = repo_inscricoes
        self._repo_participantes = repo_participantes
        self._repo_eventos = repo_eventos

    def criar(self, participante_id: int, evento_id: int) -> dict:
        dados_participante = self._repo_participantes.buscar_por_id(participante_id)
        if dados_participante is None:
            raise NaoEncontradoError(
                f"Participante com id {participante_id} não encontrado."
            )

        dados_evento = self._repo_eventos.buscar_por_id(evento_id)
        if dados_evento is None:
            raise NaoEncontradoError(f"Evento com id {evento_id} não encontrado.")

        participante = criar_participante(dados_participante)
        evento = Evento(
            dados_evento.get("id"),
            dados_evento["nome"],
            dados_evento["data"],
            dados_evento["vagas"],
        )
        inscricoes = self._repo_inscricoes.listar()

        if any(
            registro.get("participante_id") == participante_id
            and registro.get("evento_id") == evento_id
            for registro in inscricoes
        ):
            raise ConflitoError("O participante já está inscrito neste evento.")

        quantidade_inscritos = sum(
            registro.get("evento_id") == evento_id for registro in inscricoes
        )
        if quantidade_inscritos >= evento.vagas:
            raise ConflitoError("O evento não possui vagas disponíveis.")

        inscricao = Inscricao(None, participante, evento)
        return self._repo_inscricoes.salvar(inscricao.to_dict())

    def arrecadacao_evento(self, evento_id: int) -> dict:
        dados_evento = self._repo_eventos.buscar_por_id(evento_id)
        if dados_evento is None:
            raise NaoEncontradoError(f"Evento com id {evento_id} não encontrado.")

        evento = Evento(
            dados_evento.get("id"),
            dados_evento["nome"],
            dados_evento["data"],
            dados_evento["vagas"],
        )
        inscricoes = []
        for registro in self._repo_inscricoes.listar():
            if registro.get("evento_id") != evento_id:
                continue

            dados_participante = self._repo_participantes.buscar_por_id(
                registro["participante_id"]
            )
            if dados_participante is None:
                raise NaoEncontradoError(
                    "Participante associado a uma inscrição não foi encontrado."
                )
            inscricoes.append(
                Inscricao(
                    registro.get("id"),
                    criar_participante(dados_participante),
                    evento,
                )
            )

        total = sum(inscricao.valor() for inscricao in inscricoes)
        return {
            "evento_id": evento_id,
            "evento": evento.nome,
            "total_inscritos": len(inscricoes),
            "vagas_restantes": evento.vagas - len(inscricoes),
            "arrecadacao_total": total,
        }
