from conexao import conectar


def incluir():
    try:
        nome = input("Nome do apostador: ").strip()
        selecao = input("Selecao: ").strip()
        valor = float(input("Valor da aposta: R$ ").replace(",", "."))
    except ValueError:
        print("Valor invalido.")
        return

    if valor < 10:
        print("A aposta minima e R$ 10,00.")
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

        print("Aposta cadastrada.")

    except Exception as exc:
        print("Erro ao incluir a aposta:", exc)
        if conexao is not None:
            conexao.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()
