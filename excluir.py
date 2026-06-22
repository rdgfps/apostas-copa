from conexao import conectar
from listar import listar


def excluir():
    if not listar():
        return

    try:
        id_aposta = int(input("ID da aposta: "))
    except ValueError:
        print("ID invalido.")
        return

    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "DELETE FROM apostas WHERE id = %s",
            (id_aposta,)
        )

        conexao.commit()

        if cursor.rowcount > 0:
            print("Aposta removida.")
        else:
            print("Esse ID nao existe.")

    except Exception as exc:
        print("Erro ao excluir a aposta:", exc)
        if conexao is not None:
            conexao.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()
