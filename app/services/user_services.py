from app.models.user_model import Users
from app.schemas.user_schema import UserCreate


class UserCrud:
    """ Classe para lidar com os serviços de CRUD de 'Usuário' """

    def create(self, user_input: UserCreate, senha_hash: str) -> Users:
        """ Método de criação de um 'Usuário' """

        # Serialização do dicionário para um model conforme documentação explica
        dados = user_input.model_dump()

        dados["senha"] = senha_hash

        return Users(**dados)
