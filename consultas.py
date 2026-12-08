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
    try:
        if id_passado is not None:
            tarefaAchada = cur.execute("SELECT * from tarefas WHERE titulo = ? AND id != ?", (titulo, id_passado))
        else: tarefaAchada = cur.execute("SELECT * from tarefas WHERE titulo = ?", (titulo,))
        resultado = tarefaAchada.fetchone()
        return resultado is not None
    except Exception as erro:
        print(f"Erro ao consultar tarefa: {erro}")
        return False
    finally:
        fecharBanco(con)

