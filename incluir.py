from conexao import conectar


def incluir():
    try:
        nome = input("Nome do apostador: ").strip()
        selecao = input("Seleção: ").strip()
        valor = float(input("Valor da aposta: R$ "))
    except ValueError:
        print("Valor inválido. Informe um número para o valor da aposta.")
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
        INSERT INTO apostas (nome, selecao, valor)
        VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (nome, selecao, valor))
        conexao.commit()

        print("Aposta cadastrada com sucesso!")

    except Exception as exc:
        print("Erro ao incluir a aposta:", exc)
        if conexao is not None:
            conexao.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()