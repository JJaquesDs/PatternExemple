from sqlmodel import Session

from app.repositories.user_repo import UsuarioReposity

# Caso cheguem outros models aqui, a validação deles será feita por aqui (justificando pq 'UserValidator' está desacoplado de "user_service"


class UserValidator:
    """ Classe de validação de Usuários """

    def __init__(self, user_repo: UsuarioReposity):
        self.user_repo = user_repo

    def unique_email(self, session: Session, email: str) -> bool:

        user = self.user_repo.get_by_email(session=session, email=email)

        if user:
            raise ValueError("Email ja cadastrado")