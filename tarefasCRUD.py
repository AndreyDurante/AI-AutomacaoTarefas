from banco import conectarBanco, fecharBanco
from validacoes import validarCategoria, validarPrioridade, validarID, validarCampo, validarTituloUnico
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
        return False, mensagem
    categoriaCerta = categoria.strip().lower()
    valido, mensagem = validarCategoria(categoriaCerta)
    if not valido:
        return False, mensagem
    prioridadeCerta = prioridade.strip().lower()
    valido, mensagem = validarPrioridade(prioridadeCerta)
    if not valido:
        return False, mensagem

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
        return False, "Valores duplicados ou inválidos"
    finally:
        fecharBanco(con)
    if tarefa: return True, f"Tarefa criada com sucesso {tarefa}"
    else: return  False, "Nenhuma alteração foi feita"
    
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
        return False, "Erro em atualizar"
    finally:
        fecharBanco(con)
    if validacao: return True, f"Tarefa atualizada com sucesso {tarefa}"
    else: return False, "Tarefa não encontrada"

def atualizarTarefa(titulo, categoria, prioridade, id_procurar):
    valido, mensagem = validarID(id_procurar)
    if not valido:
        return False, mensagem
    tituloCerto = titulo.strip()
    valido, mensagem = validarTituloUnico(tituloCerto, id_procurar)
    if not valido:
        return False, mensagem
    categoriaCerta = categoria.strip().lower()
    valido, mensagem = validarCategoria(categoriaCerta)
    if not valido:
        return False, mensagem
    prioridadeCerta = prioridade.strip().lower()
    valido, mensagem = validarPrioridade(prioridadeCerta)
    if not valido:
        return False, mensagem

    con, cur = conectarBanco()
    try:
        cur.execute("""UPDATE tarefas SET titulo = ?, categoria = ?, prioridade = ?
                    WHERE id = ?""",
                    (tituloCerto, categoriaCerta, prioridadeCerta, id_procurar))
        validacao = cur.rowcount
        cur.execute("SELECT * FROM tarefas WHERE id = ?", (id_procurar,))
        tarefa = cur.fetchone()
        con.commit()
    except sqlite3.IntegrityError:
        con.rollback()
        return False, "Valores duplicados ou inválidos"
    finally:
        fecharBanco(con)
    if validacao: return True, f"Tarefa alterada com sucesso {tarefa}"
    else: return False, "Nenhuma alteração foi feita"

def atualizarCampoTarefa(campo, valor, id_procurar):
    valido, mensagem = validarID(id_procurar)
    if not valido:
        return False, mensagem
    campoValido, mensagem = validarCampo(campo)
    if campoValido:
        con, cur = conectarBanco()
        try:
            if campo == "titulo":
                valorValidado, mensagemValor = validarTituloUnico(valor, id_procurar)
            elif campo == "categoria":
                valorValidado, mensagemValor = validarCategoria(valor)
            elif campo == "prioridade": 
                valorValidado, mensagemValor = validarPrioridade(valor)
            if valorValidado:
                cur.execute(f"""UPDATE tarefas SET {campo} = ? WHERE id = ?""", (valor, id_procurar))
                validacao = cur.rowcount
                con.commit()
                cur.execute("SELECT * FROM tarefas WHERE id = ?", (id_procurar,))
                tarefa = cur.fetchone()
                if validacao:
                    return True, f"Tarefa alterada com sucesso {tarefa}"
                else:
                    return False, "Nenhuma alteração foi feita"
            else: return False, mensagemValor
        except sqlite3.IntegrityError:
            con.rollback()
            return False, "Valores duplicados ou inválidos"
        finally:
            fecharBanco(con)

def excluirTarefa(id):
    con, cur = conectarBanco()
    try:
        cur.execute("DELETE FROM tarefas WHERE id = ?", (id,))
        verificacao = cur.rowcount
        con.commit()
    except Exception:
        con.rollback()
        return False, "Erro"
    finally:
        fecharBanco(con)
    if verificacao: return True, "Tarefa excluída com sucesso" 
    else: return False, "Tarefa não encontrada"


