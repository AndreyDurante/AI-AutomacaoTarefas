from banco import fecharBanco, conectarBanco

def verificarPendencia(numero):
    if numero == 0:
        return "Pendente"
    else: return "Concluída"

def validarCategoria(categoria):
    if categoria.lower().strip() not in ["estudos", "trabalhos"]:
        return False, "Categoria inválida. Use 'estudos' ou 'trabalhos'."
    return True, ""

def validarTitulo(titulo):
    if not titulo.strip():
        return False, "Um título precisa ser preenchido."
    return True, ""

def validarPrioridade(prioridade):
    if prioridade.lower().strip() not in ["alta", "media", "baixa"]:
        return False, "Prioridade inválida. Use 'alta', 'media' ou 'baixa'."
    return True, ""

def solicitarValor(mensagem, funcaoValidacao):
    while True:
        valor = input(mensagem)
        valido, mensagemErro = funcaoValidacao(valor)
        if valido:
            return valor
        print(mensagemErro)

def verificarExistenciaTarefa(titulo):
    con, cur = conectarBanco()
    tarefaAchada = cur.execute("SELECT * from tarefas WHERE titulo = ?", (titulo,))
    resultado = tarefaAchada.fetchone()
    fecharBanco(con)
    return resultado is not None

def validarTituloUnico(titulo):
    tituloValido, mensagemErro = validarTitulo(titulo)
    if not tituloValido:
        return False, mensagemErro

    if verificarExistenciaTarefa(titulo):
        return False, "Já existe uma tarefa com esse título"

    return True, ""