
from sqlmodel import SQLModel, Field

from typing import Optional


class UserBase(SQLModel):
    """ Classe Base (para reutilização no sistema)"""
    nome: str = Field(nullable=False, index=True, max_length=45)
    email: str = Field(nullable=False, max_length=45)
    is_active: bool = Field(default=True, nullable=False)


class Users(UserBase, table=True):
    """ Classe que se torna tabela no Banco (Está herdando de base, mas adicionando os dados sensíveis para somente ir ao banco e não vazar na API`)"""
    user_id: Optional[int] = Field(default=None, primary_key=True)
    senha: str = Field(nullable=False, max_length=80)
