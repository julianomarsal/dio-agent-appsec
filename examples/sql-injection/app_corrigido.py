"""Versão corrigida com consulta parametrizada em SQLite local."""
import sqlite3

def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", ("aluno", "dio-lab-2026"))
    return conexao

def autenticar_seguro(conexao, usuario, senha):
    consulta = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    return conexao.execute(consulta, (usuario, senha)).fetchone()

def main():
    conexao = criar_banco()
    print("Laboratório local com consulta parametrizada. Conta: aluno / dio-lab-2026")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login aceito." if autenticar_seguro(conexao, usuario, senha) else "Credenciais inválidas.")
    conexao.close()

if __name__ == "__main__":
    main()
