from conexao import conectar
from listar import listar


def alterar():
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
            "SELECT nome, selecao, valor FROM apostas WHERE id = %s",
            (id_aposta,)
        )

        aposta = cursor.fetchone()

        if aposta is None:
            print("Esse ID nao existe.")
            return

        nome_atual, selecao_atual, valor_atual = aposta

        print("Deixe em branco para manter o valor atual.")

        nome = input(f"Novo nome [{nome_atual}]: ").strip()
        selecao = input(f"Nova selecao [{selecao_atual}]: ").strip()
        valor_digitado = input(f"Novo valor [R$ {float(valor_atual):.2f}]: ").strip()

        if not nome:
            nome = nome_atual

        if not selecao:
            selecao = selecao_atual

        if valor_digitado:
            try:
                valor = float(valor_digitado.replace(",", "."))
            except ValueError:
                print("Valor invalido.")
                return
        else:
            valor = float(valor_atual)

        if valor < 10:
            print("A aposta minima e R$ 10,00.")
            return

        sql = """
        UPDATE apostas
        SET nome = %s, selecao = %s, valor = %s
        WHERE id = %s
        """

        cursor.execute(sql, (nome, selecao, valor, id_aposta))
        conexao.commit()

        if cursor.rowcount > 0:
            print("Aposta atualizada.")

    except Exception as exc:
        print("Erro ao alterar a aposta:", exc)
        if conexao is not None:
            conexao.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()
