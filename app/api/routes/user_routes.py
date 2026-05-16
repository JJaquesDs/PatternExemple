from fastapi import APIRouter, Depends

from sqlmodel import Session
from sqlalchemy.exc import IntegrityError

from app.api.dependencies import get_user_facade, get_session

from app.facades.user_facade import UserFacade
from app.schemas.user_schema import UserRead, UserReadPassword, UserCreate

router = APIRouter(prefix="/user", tags=["Users"])


@router.post("/", response_model=UserRead, description="Rota para criar Usuários")
def create_user_route(
        user_input: UserCreate,
        session: Session = Depends(get_session),
        facade: UserFacade = Depends(get_user_facade)
):
    """ Rota para criar um 'Usuário """
    try:
        user = facade.create_user(session=session, user_input=user_input)

        session.commit()
        session.refresh(user)  # Atualiza o objeto/model

        return user
    except IntegrityError:
        raise ValueError("Erro ao salvar o usuário")


@router.get("/read", response_model=list[UserRead], description="Rota para ler usuáros (listar)")
def read_all_users(
        session: Session = Depends(get_session),
        facade: UserFacade = Depends(get_user_facade)
):
    """ Rota para listar todos os usuários """

    return facade.read_users(session=session)



