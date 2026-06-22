from conexao import conectar
from rich.console import Console
from rich.table import Table

console = Console()


def listar():
    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT id, nome, selecao, valor
            FROM apostas
            ORDER BY nome
        """)

        apostas = cursor.fetchall()

        if not apostas:
            print("Nenhuma aposta cadastrada.")
            return False

        tabela = Table(title="Apostas da Copa do Mundo 2026")
        tabela.add_column("ID")
        tabela.add_column("Nome")
        tabela.add_column("Selecao")
        tabela.add_column("Valor")

        for aposta in apostas:
            tabela.add_row(
                str(aposta[0]),
                aposta[1],
                aposta[2],
                f"R$ {float(aposta[3]):.2f}"
            )

        console.print(tabela)
        return True

    except Exception as exc:
        print("Erro ao listar as apostas:", exc)
        return False

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()
