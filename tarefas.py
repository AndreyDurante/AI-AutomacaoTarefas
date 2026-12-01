from banco import conectarBanco, fecharBanco

def listarTarefas():
    con, cur = conectarBanco()
    res = cur.execute("SELECT * from tarefas")
    tarefas = res.fetchall()
    fecharBanco(con)

    return tarefas

def criarTarefa(titulo, categoria, prioridade):
    con, cur = conectarBanco()
    cur.execute("""INSERT INTO tarefas (
    titulo,
    categoria,
    prioridade)
    VALUES (?, ?, ?)
    """, (titulo, categoria, prioridade)
    )

    id_tarefa = cur.lastrowid
    cur.execute("SELECT * FROM tarefas WHERE id = ?", (id_tarefa,))
    tarefa = cur.fetchone()
    con.commit()
    fecharBanco(con)
    if tarefa:
        return f"Tarefa criada com sucesso {tarefa}"
    else: return "Nenhuma alteração foi feita"

def atualizarTarefa(id):
    con, cur = conectarBanco()
    cur.execute("UPDATE tarefas SET concluida = CASE WHEN concluida = 0 THEN 1 ELSE 0 END WHERE id = ?", (id,))
    validacao = cur.rowcount
    cur.execute("SELECT * FROM tarefas WHERE id = ?", (id,))
    tarefa = cur.fetchone()
    fecharBanco(con)
    if validacao:
        return f"Tarefa atualizada com sucesso {tarefa}"
    else: return "Tarefa não encontrada"

def excluirTarefa(id):
    con, cur = conectarBanco()
    cur.execute("DELETE from tarefas WHERE id = ?", (id,))
    verificacao = cur.rowcount
    fecharBanco(con)
    if verificacao:
        return "Tarefa excluída com sucesso"
    else: return "Tarefa não encontrada"

def verificarPendencia(numero):
    if numero == 0:
        return "Pendente"
    else: return "Concluída"


