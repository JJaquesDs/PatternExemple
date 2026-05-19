from app.models.user_model import UserBase


class UserCreate(UserBase):
    """ Classe schema para criar 'Usuários' """

    nome: str
    email: str
    senha: str
    is_active: bool = True


class UserRead(UserBase):
    """ Classe schema para ler 'Usuários' (não retorna senhas)"""

    user_id: int
    nome: str
    email: str
    is_active: bool


class UserReadPassword(UserBase):
    """ Classe schema para ler 'Usuários' com senha (hash) — uso interno """

    user_id: int
    senha: str
