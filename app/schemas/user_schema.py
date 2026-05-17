from app.models.user_model import UserBase


class UserCreate(UserBase):
    """ Classe schema para criar 'Usuários' """

    nome: str
    email: str
    senha: str


class UserRead(UserBase):
    """ Classe schema para ler 'Usuários' (não retorna senhas)"""

    user_id: int
    nome: str
    email: str


class UserReadPassword(UserBase):
    """ Classe schema para ler 'Usuários' com senha (hash) — uso interno """

    user_id: int
    senha: str
