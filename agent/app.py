import sqlite3
from contextlib import closing


BANCO_PADRAO = "banco_de_dados_db"


def fazer_login(usuario: str, senha: str, banco: str = BANCO_PADRAO) -> str:
    """Autentica sem interpolar dados do usuário na consulta SQL."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado"
    if not usuario or not senha:
        return "Acesso Negado"

    try:
        with closing(sqlite3.connect(banco)) as conexao:
            resultado = conexao.execute(
                "SELECT 1 FROM usuarios "
                "WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            ).fetchone()
    except sqlite3.Error:
        # Falha fechada e sem expor detalhes internos do banco.
        return "Acesso Negado"

    return "Acesso Permitido" if resultado else "Acesso Negado"
