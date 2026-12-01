from banco import conectarBanco, fecharBanco

def listarTarefas():
    con, cur = conectarBanco()
    res = cur.execute("SELECT * from tarefas")
    tarefas = res.fetchall()
    fecharBanco(con)

    return tarefas

def criarTarefa(titulo, categoria, prioridade):
    if not titulo.strip() or not categoria.strip() or not prioridade.strip() :
        return "É necessário adicionar um título"
    if categoria.lower().strip() not in ["estudos", "trabalhos"]:
        return "Categoria inválida"
    if prioridade.lower().strip() not in ["alta", "media", "baixa"]:
        return "Prioridade inválida"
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
