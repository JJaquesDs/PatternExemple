from sqlmodel import select

from sqlmodel import Session

from typing import Type, TypeVar, Generic

ModelTipo = TypeVar("ModelTipo")  # Tipo genérico para entrada chamado "ModelTipo"
CreateSchemaTipo = TypeVar("CreateSchemaTipo")  # Tipo genérico para entrada chamado "ModelTipo"


class BaseRepository(Generic[ModelTipo]):
    """ Classe de repositório base """

    def __init__(self, model: Type[ModelTipo], campo_id: str = "user_id"):
        """ Incialização da classe """

        self.model = model
        self.campo_id = campo_id

    def get_by_id(self, session: Session, model_id: int):
        """ Método para pegar models por user_id"""

        # retornando entidade baseada pela primary-key
        return session.get(entity=self.model, ident=model_id)

    def get_all(self, session: Session):
        """ Método para retornar todos os models """

        return session.exec(statement=select(self.model)).all()

    def create_model(self, session: Session, obj_input: CreateSchemaTipo) -> ModelTipo:
        """ Método para instanciar models """

        # Converter o schema para dict
        dados = obj_input.model_dump()

        db_obj = self.model(**dados)

        session.add(db_obj)
        session.flush()

        return db_obj

