from banco import fecharBanco, conectarBanco
from consultas import verificarExistenciaTarefa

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

def validarCampo(campo):
    camposDisponiveis = ["titulo", "categoria", "prioridade"]
    if campo not in camposDisponiveis:
        return False, "Campo inválido, tente: titulo, categoria, prioridade"
    else: return True, "Campo válido, parabéns"

def validarValor(campo, valor, id_passado=None):
    if campo == "titulo":
        return validarTituloUnico(valor, id_passado)
    elif campo == "categoria":
        return validarCategoria(valor)
    elif campo == "prioridade":
        return validarPrioridade(valor)

def validarTituloUnico(titulo, id_passado=None):
    tituloValido, mensagemErro = validarTitulo(titulo)
    if not tituloValido:
        return False, mensagemErro

    if verificarExistenciaTarefa(titulo, id_passado):
        return False, "Já existe uma tarefa com esse título"

    return True, ""