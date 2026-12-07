from validacoes import validarTitulo
from banco import fecharBanco, conectarBanco

def solicitarValor(mensagem, funcaoValidacao):
    while True:
        valor = input(mensagem)
        valido, mensagemErro = funcaoValidacao(valor)
        if valido:
            return valor
        print(mensagemErro)

def verificarExistenciaTarefa(titulo, id_passado=None):
    con, cur = conectarBanco()
    if id_passado is not None:
        tarefaAchada = cur.execute("SELECT * from tarefas WHERE titulo = ? AND id != ?", (titulo, id_passado))
    else: tarefaAchada = cur.execute("SELECT * from tarefas WHERE titulo = ?", (titulo,))
    resultado = tarefaAchada.fetchone()
    fecharBanco(con)
    return resultado is not None

def validarTituloUnico(titulo, id_passado=None):
    tituloValido, mensagemErro = validarTitulo(titulo)
    if not tituloValido:
        return False, mensagemErro

    if verificarExistenciaTarefa(titulo, id_passado):
        return False, "Já existe uma tarefa com esse título"

    return True, ""