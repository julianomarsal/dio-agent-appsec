"""Demonstração didática de SQL Injection em SQLite local e em memória."""
import sqlite3

def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", ("aluno", "dio-lab-2026"))
    return conexao

def autenticar_vulneravel(conexao, usuario, senha):
    # ERRO INTENCIONAL: entrada concatenada diretamente na consulta.
    consulta = f"SELECT id FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    return conexao.execute(consulta).fetchone()

def main():
    conexao = criar_banco()
    print("Laboratório local SQLite em memória. Conta: aluno / dio-lab-2026")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login aceito." if autenticar_vulneravel(conexao, usuario, senha) else "Credenciais inválidas.")
    conexao.close()

if __name__ == "__main__":
    main()
