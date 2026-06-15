from conexao import conectar


def excluir():
    try:
        id_aposta = int(input("ID da aposta: "))
    except ValueError:
        print("ID inválido.")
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
            print("Aposta removida com sucesso!")
        else:
            print("Aposta não encontrada.")

    except Exception as exc:
        print("Erro ao excluir a aposta:", exc)
        if conexao is not None:
            conexao.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()