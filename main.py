from tarefasCRUD import listarTarefas, alternarStatusTarefa, criarTarefa, excluirTarefa, atualizarTarefa, atualizarCampoTarefa
from validacoes import validarCategoria, validarPrioridade, verificarPendencia, validarID, validarTituloUnico, validarCampo, validarValor
from consultas import solicitarValor

def menu():
    while True:
        print("\n")
        print("========== ORGANIZADOR DE TAREFAS ==========")
        print("1. Criar tarefa")
        print("2. Listar tarefas")
        print("3. Concluir/desmarcar tarefa")
        print("4. Editar uma tarefa")
        print("5. Excluir tarefa")
        print("0. Sair")
        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números")
            continue

        if escolha == 1:
            titulo = solicitarValor("Digite o título: ", validarTituloUnico)
            categoria = solicitarValor("Digite a categoria: ", validarCategoria)
            prioridade = solicitarValor("Digite a prioridade: ", validarPrioridade)
            retornoFuncao, mensagemFuncao = (criarTarefa(titulo, categoria, prioridade))
            print(mensagemFuncao)
        elif escolha == 2:
            tarefas = listarTarefas()
            print("\n")
            if not tarefas:
                print("Não há tarefas")
            else:
                print("Tarefas:")
                for tarefa in tarefas:
                    print(f"ID: {tarefa[0]}")
                    print(f"título: {tarefa[1]}")
                    print(f"categoria: {tarefa[2]}")
                    print(f"prioridade: {tarefa[3]}")
                    print(f"status: {verificarPendencia(tarefa[4])}")
                    print("\n")
        elif escolha == 3:
            while True:
                try:
                    id_tarefa = int(input("Digite o ID da tarefa: "))
                except ValueError:
                    print("Digite apenas números")
                    continue
                retornoFuncao, mensagemFuncao = alternarStatusTarefa(id_tarefa)
                print(mensagemFuncao)
                if not retornoFuncao:
                    continue
                break
        elif escolha == 4:
            while True:
                try:
                    nivelAlteracao = int(input("Digite 1 para alterar todos os campos de uma tarefa, 2 para escolher o campo a ser alterado e 0 para sair: "))
                except ValueError:
                    return "Valor digitado inválido"
                if nivelAlteracao == 1:
                    id_procurar = solicitarValor("Digite o ID da tarefa a ser alterada: ", validarID)
                    titulo = solicitarValor("Digite o novo título: ", lambda tituloVerificado: validarTituloUnico(tituloVerificado, id_procurar))
                    categoria = solicitarValor("Digite a nova categoria: ", validarCategoria)
                    prioridade = solicitarValor("Digite a nova prioridade: ", validarPrioridade)
                    retornoFuncao, mensagemFuncao = (atualizarTarefa(titulo, categoria, prioridade, int(id_procurar)))
                    print(mensagemFuncao)
                elif nivelAlteracao == 2:
                    id_procurar = solicitarValor("Digite o ID da tarefa a ser alterada: ", validarID)
                    campoOperacao = solicitarValor("Digite o campo a ser alterado: ", validarCampo)
                    valorOperacao = solicitarValor("Digite o novo valor: ", lambda valor: validarValor(campoOperacao, valor, id_procurar))
                    retornoFuncao, mensagemFuncao = atualizarCampoTarefa(campoOperacao, valorOperacao, id_procurar)
                    if retornoFuncao:
                        print(mensagemFuncao)
                    else:
                        print(f"Erro ao atualizar: {mensagemFuncao}")
                        continue
                elif nivelAlteracao == 0:
                    break
                else: 
                    print("Digite um valor válido")
                    continue
                break
        elif escolha == 5:
            while True:
                try:
                    id_tarefa = int(input("Digite o ID da tarefa a ser excluído: "))
                except ValueError:
                    print("Digite apenas números")
                    continue
                retornoFuncao, mensagemFuncao = excluirTarefa(id_tarefa)
                print(mensagemFuncao)
                if not retornoFuncao:
                    continue
                break
        elif escolha == 0:
            print("Obrigado por utilizar nosso sistema!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()