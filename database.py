import sqlite3
import os
from contextlib import closing

BANCO = os.environ.get(
    "DATABASE_PATH", "avaliacoes.db"
)


def criar_banco():
    with closing(sqlite3.connect(BANCO)) as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS avaliacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dados TEXT NOT NULL,
                transparencia TEXT NOT NULL,
                vies TEXT NOT NULL,
                seguranca TEXT NOT NULL,
                supervisao TEXT NOT NULL,
                pontuacao INTEGER NOT NULL
                    CHECK (pontuacao BETWEEN 0 AND 10),
                nivel TEXT NOT NULL,
                data_avaliacao DATETIME
                    DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conexao.commit()


def salvar_avaliacao(respostas, pontuacao, nivel):
    criar_banco()

    with closing(sqlite3.connect(BANCO)) as conexao:
        conexao.execute("""
            INSERT INTO avaliacoes (
                dados,
                transparencia,
                vies,
                seguranca,
                supervisao,
                pontuacao,
                nivel
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            respostas["dados"],
            respostas["transparencia"],
            respostas["vies"],
            respostas["seguranca"],
            respostas["supervisao"],
            pontuacao,
            nivel
        ))
        conexao.commit()


def consultar_avaliacoes():
    criar_banco()

    with closing(sqlite3.connect(BANCO)) as conexao:
        conexao.row_factory = sqlite3.Row

        resultados = conexao.execute("""
            SELECT * FROM avaliacoes
            ORDER BY id DESC
        """).fetchall()

        return [dict(linha) for linha in resultados]

def contar_avaliacoes():
    with closing(sqlite3.connect(BANCO)) as conexao:
        resultado = conexao.execute("""
            SELECT COUNT(*) FROM avaliacoes
        """).fetchone()

        return resultado[0]
    
def consultar_por_nivel(nivel):
    with closing(sqlite3.connect(BANCO)) as conexao:
        conexao.row_factory = sqlite3.Row

        resultados = conexao.execute("""
            SELECT * FROM avaliacoes
            WHERE nivel = ?
            ORDER BY id DESC
        """, (nivel,)).fetchall()

        return [dict(linha) for linha in resultados]

    
def media_pontuacoes():
    with closing(sqlite3.connect(BANCO)) as conexao:
        resultado = conexao.execute("""
            SELECT AVG(pontuacao) FROM avaliacoes
        """).fetchone()

        return round(resultado[0], 2) if resultado[0] is not None else 0    

def resumo_riscos():
    with closing(sqlite3.connect(BANCO)) as conexao:
        resultados = conexao.execute("""
            SELECT nivel, COUNT(*) AS quantidade
            FROM avaliacoes
            GROUP BY nivel
        """).fetchall()

        return {
            linha[0]: linha[1]
            for linha in resultados
        }

if __name__ == "__main__":
    criar_banco()
    print("Banco de dados criado com sucesso!")
