from banco import fecharBanco, conectarBanco

def verificarPendencia(numero):
    if numero == 0:
        return "Pendente"
    return "Concluída"

def validarCategoria(categoria):
    if not isinstance(categoria, str) or categoria.lower().strip() not in ["estudos", "trabalhos"]:
        return False, "Categoria inválida. Use 'estudos' ou 'trabalhos'."
    return True, ""

def validarTitulo(titulo):
    if not isinstance(titulo, str) or not titulo.strip():
        return False, "Um título precisa ser preenchido."
    return True, ""

def validarPrioridade(prioridade):
    if not isinstance(prioridade, str) or prioridade.lower().strip() not in ["alta", "media", "baixa"]:
        return False, "Prioridade inválida. Use 'alta', 'media' ou 'baixa'."
    return True, ""

def validarID(id_passado):
    con, cur = conectarBanco()
    try:
        tarefa = cur.execute("SELECT 1 FROM tarefas WHERE id = ?", (id_passado,)).fetchone()
    finally:
        fecharBanco(con)

    if tarefa is None:
        return False, "ID inválido"
    return True, "ID válido"