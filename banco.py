import sqlite3
def conectarBanco():
    con = sqlite3.connect("tarefas.db")
    cur = con.cursor()
    return con, cur

def fecharBanco(con):
    con.commit()
    con.close()
# cur.execute("""CREATE TABLE IF NOT EXISTS tarefas (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     titulo TEXT,
#     categoria TEXT,
#     prioridade TEXT,
#     concluida INTEGER DEFAULT 0)""")


# cur.execute(f"""INSERT INTO tarefas (
#     titulo,
#     categoria,
#     prioridade)
#     VALUES (?, ?, ?)
#     """, (f'Estudar Python {i}', f'Estudos{i}', f'Alta{i}')
#     )

# res = cur.execute("DELETE FROM tarefas WHERE id = 2")
# print(res.fetchall())



