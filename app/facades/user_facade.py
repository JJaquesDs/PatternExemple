from sqlmodel import Session
from app.schemas.user_schema import UserCreate, UserRead, UserReadPassword
from app.models.user_model import Users


class UserFacade:

    def __init__(
        self,
        validator,
        password_service,
        repository,
        user_crud
    ):
        self.validator = validator
        self.password_service = password_service
        self.repository = repository
        self.user_crud = user_crud

    def create_user(
        self,
        session: Session,
        user_input: UserCreate
    ) -> Users:

        # Validação
        self.validator.unique_email(session, user_input.email)

        # hash da senha
        senha_hash = self.password_service.get_password_hash(user_input.senha)

        # Criação do model
        user = self.user_crud.create(user_input, senha_hash)

        # persistência
        return self.repository.create_model(session, user)

    def read_users(
            self,
            session: Session
    ) -> list[UserRead]:
        """ Método para listar todos 'Usuários' """

        users = self.repository.get_all(session)

        # Retorna os 'Usuários' que encontrar (Ou uma lista vazia caso nao haja)
        return users

    def read_user_by_id(
            self,
            user_id: int,
            session: Session
    ) -> UserReadPassword | None: # Pode retornar nada caso não haja
        """ Método que retorna um 'Usuário' pelo 'user_id' """

        user = self.repository.get_by_id(session=session, model_id=user_id)

        return user
