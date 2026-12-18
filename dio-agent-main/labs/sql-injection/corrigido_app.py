import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"


def fazer_login(usuario, senha):
        """Autentica sem interpolar dados do usuário na consulta SQL."""
        if not isinstance(usuario, str) or not isinstance(senha, str):
            return "Acesso Negado."

        if not usuario or not senha:
            return "Acesso Negado."

        try:
            with closing(sqlite3.connect(DB_PATH)) as conexao:
                cursor = conexao.cursor()
                cursor.execute(
                    "SELECT 1 FROM usuarios "
                    "WHERE username = ? AND password = ? LIMIT 1",
                    (usuario, senha),
                )
                autenticado = cursor.fetchone() is not None
        except sqlite3.Error:
            # Não exponha detalhes do banco ao chamador.
            return "Acesso Negado."