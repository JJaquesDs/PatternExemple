import bcrypt


class PassworService:
    """ Classe service de Senhas """

    def get_password_hash(self, senha: str) -> str:
        """ Método que retorna hashed senha """

        # Transformando em bytes para bcrypt trabalhar
        hashed = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt())

        # Devolvendo como utf-8
        return hashed.decode("utf-8")

    def check_password(self, senha_input: str, senha_hash: str) -> bool:
        """ Método para retornar se senha foi autenticada """

        # Enconding de senhas em bytes para utf-8
        return bcrypt.checkpw(senha_input.encode("utf-8"), senha_hash.encode("ut-8"))
