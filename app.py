# Laboratório educativo de segurança de aplicações
# Demonstração de consultas SQL parametrizadas

import sqlite3


def localizar(banco, nome):
    """Consulta um cadastro utilizando parâmetros."""

    return banco.execute(
        "SELECT id FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()


def exemplo():
    """Cria um banco temporário com dados fictícios."""

    banco = sqlite3.connect(":memory:")

    banco.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT UNIQUE)"
    )

    banco.execute(
        "INSERT INTO usuarios VALUES (1, ?)", ("D'Ávila",)
    )

    return banco


if __name__ == "__main__":
    db = exemplo()

    try:
        print("Cadastro localizado:", localizar(db, "D'Ávila") == (1,))

    finally:
        db.close()
