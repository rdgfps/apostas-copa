from conexao import conectar
from rich.console import Console
from rich.table import Table

console = Console()


def simular():
    selecao_campea = input("Seleção campeã: ").strip()

    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(
            """
            SELECT nome, valor
            FROM apostas
            WHERE LOWER(selecao) = LOWER(%s)
            """,
            (selecao_campea,)
        )

        vencedores = cursor.fetchall()

        if not vencedores:
            print("Nenhum vencedor encontrado.")
            return

        cursor.execute("SELECT SUM(valor) FROM apostas")
        premio_total = cursor.fetchone()[0] or 0.0
        premio_total = float(premio_total)

        total_vencedores = sum(float(vencedor[1]) for vencedor in vencedores)

        print(f"Total arrecadado: R$ {premio_total:.2f}")
        print(f"Total apostado pelos vencedores: R$ {total_vencedores:.2f}")

        tabela = Table(title="Resultado da Simulação")
        tabela.add_column("Nome")
        tabela.add_column("Valor Apostado")
        tabela.add_column("Prêmio")

        for nome, valor in vencedores:
            premio = (float(valor) / total_vencedores) * premio_total
            tabela.add_row(
                nome,
                f"R$ {float(valor):.2f}",
                f"R$ {premio:.2f}"
            )

        console.print(tabela)

    except Exception as exc:
        print("Erro ao simular o resultado:", exc)

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()