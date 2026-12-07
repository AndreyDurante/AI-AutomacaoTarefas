from tarefasCRUD import listarTarefas, alternarStatusTarefa, criarTarefa, excluirTarefa, atualizarTarefa
from validacoes import validarCategoria, validarPrioridade, verificarPendencia, validarID
from consultas import solicitarValor, verificarExistenciaTarefa, validarTituloUnico
import sqlite3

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
            print(criarTarefa(titulo, categoria, prioridade))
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
                resultado = alternarStatusTarefa(id_tarefa)
                print(resultado)
                if resultado == "Tarefa não encontrada":
                    continue
                break
        elif escolha == 4:
            id_procurar = solicitarValor("Digite o ID da tarefa a ser alterada: ", validarID)
            titulo = solicitarValor("Digite o novo título: ", validarTituloUnico)
            categoria = solicitarValor("Digite a nova categoria: ", validarCategoria)
            prioridade = solicitarValor("Digite a nova prioridade: ", validarPrioridade)
            print(atualizarTarefa(titulo, categoria, prioridade, int(id_procurar)))
        elif escolha == 5:
            while True:
                try:
                    id_tarefa = int(input("Digite o ID da tarefa a ser excluído: "))
                except ValueError:
                    print("Digite apenas números")
                    continue
                resultado = excluirTarefa(id_tarefa)
                print(resultado)
                if resultado == "Tarefa não encontrada":
                    continue
                break
        elif escolha == 0:
            print("Obrigado por utilizar nosso sistema!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()