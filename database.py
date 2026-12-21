import sqlite3
from datetime import datetime
import pandas as pd

DB_NAME = "empresas.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS empresas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cnpj TEXT NOT NULL,
            razao_social TEXT NOT NULL,
            nome_fantasia TEXT,
            situacao TEXT,
            uf TEXT,
            municipio TEXT,
            cnae_principal TEXT,
            capital_social REAL,
            data_consulta TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def salvar_empresa(empresa: dict):
    conn = conectar()
    cursor = conn.cursor()
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
    cursor.execute("""
        INSERT INTO empresas (
            cnpj, razao_social, nome_fantasia, situacao,
            uf, municipio, cnae_principal, capital_social, data_consulta
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        empresa["cnpj"], empresa["razao_social"], empresa["nome_fantasia"],
        empresa["situacao"], empresa["uf"], empresa["municipio"],
        empresa["cnae_principal"], empresa["capital_social"], data_atual
    ))
    conn.commit()
    conn.close()

def listar_empresas():
    conn = conectar()
    df = pd.read_sql_query("SELECT * FROM empresas ORDER BY id DESC", conn)
    conn.close()
    return df

def excluir_empresa(id_registro: int):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM empresas WHERE id = ?", (id_registro,))
    conn.commit()
    conn.close()