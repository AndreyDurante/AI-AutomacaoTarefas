from banco import conectarBanco, fecharBanco
from validacoes import validarCategoria, validarPrioridade, validarID
from consultas import validarTituloUnico
import sqlite3

def listarTarefas():
    con, cur = conectarBanco()
    try:
        return cur.execute("SELECT * FROM tarefas").fetchall()
    finally:
        fecharBanco(con)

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
        cur.execute("""INSERT INTO tarefas (titulo, categoria, prioridade)
        VALUES (?, ?, ?)""", (tituloCerto, categoriaCerta, prioridadeCerta))
        id_tarefa = cur.lastrowid
        con.commit()
        cur.execute("SELECT * FROM tarefas WHERE id = ?", (id_tarefa,))
        tarefa = cur.fetchone()
    except sqlite3.IntegrityError:
        con.rollback()
        return "Valores duplicados ou inválidos"
    finally:
        fecharBanco(con)

    return f"Tarefa criada com sucesso {tarefa}" if tarefa else "Nenhuma alteração foi feita"

def alternarStatusTarefa(id_passado):
    con, cur = conectarBanco()
    try:
        cur.execute("""UPDATE tarefas SET concluida = CASE WHEN concluida = 0 THEN 1 ELSE 0 END
                    WHERE id = ?""", (id_passado,))
        validacao = cur.rowcount
        cur.execute("SELECT * FROM tarefas WHERE id = ?", (id_passado,))
        tarefa = cur.fetchone()
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        fecharBanco(con)
    return f"Tarefa atualizada com sucesso {tarefa}" if validacao else "Tarefa não encontrada"

def atualizarTarefa(titulo, categoria, prioridade, id_procurar):
    tituloCerto = titulo.strip()
    valido, mensagem = validarTituloUnico(tituloCerto, id_procurar)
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
    valido, mensagem = validarID(id_procurar)
    if not valido:
        return mensagem

    con, cur = conectarBanco()
    try:
        cur.execute("""UPDATE tarefas SET titulo = ?, categoria = ?, prioridade = ?
                    WHERE id = ?""",
                    (tituloCerto, categoriaCerta, prioridadeCerta, id_procurar))
        validacao = cur.rowcount
        con.commit()
        cur.execute("SELECT * FROM tarefas WHERE id = ?", (id_procurar,))
        tarefa = cur.fetchone()
    except sqlite3.IntegrityError:
        con.rollback()
        return "Valores duplicados ou inválidos"
    finally:
        fecharBanco(con)

    return f"Tarefa alterada com sucesso {tarefa}" if validacao else "Nenhuma alteração foi feita"

def excluirTarefa(id):
    con, cur = conectarBanco()
    try:
        cur.execute("DELETE FROM tarefas WHERE id = ?", (id,))
        verificacao = cur.rowcount
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        fecharBanco(con)
    return "Tarefa excluída com sucesso" if verificacao else "Tarefa não encontrada"

if __name__ == "__main__":
    # Código para testar as funções, se necessário
    pass

