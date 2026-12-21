import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha_secreta')")

    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"

    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()


if __name__ == "__main__":
    u = input("Usuário: ")
    s = input("Senha: ")
    if login(u, s):
        print("Acesso permitido!")
    else:
        print("Acesso negado.")