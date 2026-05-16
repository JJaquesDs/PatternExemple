#
# Arquivo para gerenciar dependências da API
#

from sqlmodel import Session

from app.core.database import engine

from app.facades.user_facade import UserFacade

from app.repositories.user_repo import UsuarioReposity

from app.services.user_services import UserCrud
from app.services.validate_services import UserValidator
from app.services.password_service import PassworService


# Dependência facade
def get_user_facade() -> UserFacade:

    # Criando arvore de dependência, pois UserValidator precisa de um repositório
    user_repo = UsuarioReposity()

    validator = UserValidator(user_repo=user_repo)

    return UserFacade(
        validator=validator,  # Como já setado em cima, só usando novamente para atribuir
        password_service=PassworService(),
        repository=user_repo,  # idem explicação à cima
        user_crud=UserCrud()
    )


# Dependência de sessão
def get_session():
    with Session(engine) as session:
        yield session

