from conexao import conectar


def alterar():
    try:
        id_aposta = int(input("ID da aposta: "))
    except ValueError:
        print("ID inválido.")
        return

    nome = input("Novo nome: ").strip()
    selecao = input("Nova seleção: ").strip()

    try:
        valor = float(input("Novo valor: R$ "))
    except ValueError:
        print("Valor inválido. Informe um número para o valor.")
        return

    if valor < 10:
        print("O valor mínimo da aposta é R$ 10,00.")
        return

    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        UPDATE apostas
        SET nome = %s, selecao = %s, valor = %s
        WHERE id = %s
        """

        cursor.execute(sql, (nome, selecao, valor, id_aposta))
        conexao.commit()

        if cursor.rowcount > 0:
            print("Aposta atualizada com sucesso!")
        else:
            print("Aposta não encontrada.")

    except Exception as exc:
        print("Erro ao alterar a aposta:", exc)
        if conexao is not None:
            conexao.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()