from conexao import conectar


def criar_tabela():
    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql = """
        CREATE TABLE IF NOT EXISTS apostas (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(100) NOT NULL,
            selecao VARCHAR(50) NOT NULL,
            valor NUMERIC(10,2) NOT NULL CHECK (valor >= 10)
        )
        """

        cursor.execute(sql)
        conexao.commit()

    except Exception as exc:
        print("Erro ao criar a tabela de apostas:", exc)
        if conexao is not None:
            conexao.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()