#!/usr/bin/env python3
"""Laboratório local e intencionalmente vulnerável de SQL Injection.

Use apenas em ambiente local isolado. Não exponha este serviço nem reutilize
este padrão em aplicações reais. Os usuários e senhas são fictícios.
"""

from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).with_name("lab.db")


def inicializar_banco():
    """Cria o banco local e insere contas fictícias para o exercício."""
    with sqlite3.connect(DB_PATH) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )"""
        )
        cursor.executemany(
            "INSERT OR IGNORE INTO usuarios (username, password) VALUES (?, ?)",
            [("aluno", "senha123"), ("analista", "lab456")],
        )
        conexao.commit()


def fazer_login_vulneravel(usuario, senha):
    """Demonstra o erro: dados externos concatenados diretamente ao SQL."""
    with sqlite3.connect(DB_PATH) as conexao:
        cursor = conexao.cursor()
        # VULNERABILIDADE INTENCIONAL: SQL Injection por concatenação.
        query = (
            "SELECT id, username FROM usuarios "
            f"WHERE username = '{usuario}' AND password = '{senha}'"
        )
        cursor.execute(query)
        return cursor.fetchone()


def main():
    inicializar_banco()
    print("=== Laboratório local: login vulnerável ===")
    print("Contas fictícias cadastradas: aluno e analista.")
    print("Use somente neste laboratório isolado. Digite 'sair' para encerrar.\n")

    while True:
        usuario = input("Usuário: ").strip()
        if usuario.lower() == "sair":
            print("Encerrando o laboratório.")
            break
        senha = input("Senha: ")
        try:
            resultado = fazer_login_vulneravel(usuario, senha)
        except sqlite3.Error as erro:
            print(f"Erro SQL no laboratório: {erro}\n")
            continue
        if resultado:
            print(f"Acesso permitido para a conta fictícia: {resultado[1]}\n")
        else:
            print("Acesso negado.\n")


if __name__ == "__main__":
    main()
