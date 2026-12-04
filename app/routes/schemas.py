from pydantic import BaseModel


class ParticipanteCreate(BaseModel):
    tipo: str
    nome: str
    email: str
    ra: str | None = None


class ParticipanteUpdate(BaseModel):
    nome: str | None = None
    email: str | None = None
    ra: str | None = None


class EventoCreate(BaseModel):
    nome: str
    data: str
    vagas: int


class InscricaoCreate(BaseModel):
    participante_id: int
    evento_id: int
