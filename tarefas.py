from banco import conectarBanco, fecharBanco
from validacoes import validarCategoria, validarPrioridade, validarTituloUnico
import sqlite3

def listarTarefas():
    con, cur = conectarBanco()
    try:
        res = cur.execute("SELECT * from tarefas")
        tarefas = res.fetchall()
    finally:
        fecharBanco(con)

    return tarefas

def criarTarefa(titulo, categoria, prioridade):
    tituloCerto = titulo.strip()
    valido, mensagem = validarTituloUnico(tituloCerto)
    if not valido:
        return mensagem
    categoriaCerta = categoria.strip().lower()
    valido, mensagem = validarCategoria(categoriaCerta)
    if not valido:
            return mensagem
    prioridadeCerta = prioridade.strip().lower()
    valido, mensagem = validarPrioridade(prioridadeCerta)
    if not valido:
            return mensagem
    
    con, cur = conectarBanco()
    try:
        cur.execute("""INSERT INTO tarefas (
        titulo,
        categoria,
        prioridade)
        VALUES (?, ?, ?)
        """, (tituloCerto, categoriaCerta, prioridadeCerta)
        )
        id_tarefa = cur.lastrowid
        cur.execute("SELECT * FROM tarefas WHERE id = ?", (id_tarefa,))
        tarefa = cur.fetchone()
        con.commit()
    except sqlite3.IntegrityError:
        con.rollback()
        return "Valores duplicados ou inválidos"
    finally:
        fecharBanco(con)
    
    if tarefa:
        return f"Tarefa criada com sucesso {tarefa}"
    else: return "Nenhuma alteração foi feita"

def atualizarTarefa(id):
    con, cur = conectarBanco()
    try:
        cur.execute("UPDATE tarefas SET concluida = CASE WHEN concluida = 0 THEN 1 ELSE 0 END WHERE id = ?", (id,))
        validacao = cur.rowcount
        cur.execute("SELECT * FROM tarefas WHERE id = ?", (id,))
        tarefa = cur.fetchone()
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        fecharBanco(con)
    if validacao:
        return f"Tarefa atualizada com sucesso {tarefa}"
    else: return "Tarefa não encontrada"

def excluirTarefa(id):
    con, cur = conectarBanco()
    try:
        cur.execute("DELETE from tarefas WHERE id = ?", (id,))
        verificacao = cur.rowcount
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        fecharBanco(con)
    if verificacao:
        return "Tarefa excluída com sucesso"
    else: return "Tarefa não encontrada"

