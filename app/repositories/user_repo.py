from sqlmodel import Session, select

from app.core.base_repository import BaseRepository

from app.models.user_model import Users


class UsuarioReposity(BaseRepository):
    """ Classe de Repositório de 'Usuário', implementando BaseRepository"""

    def __init__(self):
        """ Inicialização """

        super().__init__(
            model=Users,
            campo_id="user_id"
        )

    def get_by_email(self, session: Session, email: str) -> Users | None:
        """ Método para retornar um 'Usuário' por 'email' """

        return session.exec(statement=select(self.model).filter_by(email=email)).first()

