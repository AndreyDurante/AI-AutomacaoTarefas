import sqlite3
def conectarBanco():
    con = sqlite3.connect("tarefas.db")
    cur = con.cursor()
    return con, cur

def fecharBanco(con):
    con.close()

con = sqlite3.connect("tarefas.db")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL UNIQUE,
    categoria TEXT NOT NULL CHECK (categoria IN('estudos', 'trabalhos')),
    prioridade TEXT NOT NULL CHECK (prioridade IN('alta', 'media', 'baixa')),
    concluida INTEGER DEFAULT 0 CHECK (concluida IN (1, 0)))""")

con.commit()
con.close()


# cur.execute(f"""INSERT INTO tarefas (
#     titulo,
#     categoria,
#     prioridade)
#     VALUES (?, ?, ?)
#     """, (f'Estudar Python {i}', f'Estudos{i}', f'Alta{i}')
#     )

# res = cur.execute("DELETE FROM tarefas WHERE id = 2")
# print(res.fetchall())



