from Tarefa import Tarefa, TarefaEstudo, TarefaTrabalho, Prioridade

# tarefas = [
#     Tarefa("Organizar rotina", "estudos", "baixa"),
#     TarefaEstudo("Estudar Python", "alta", "Programação"),
#     TarefaEstudo("Estudar SQL", "media", "Banco de Dados"),
#     TarefaTrabalho("Desenvolver API", "alta", "API de filmes")
# ]

# for tarefa in tarefas:
#     print(tarefa.exibirTipo())

prioridadeAlta = Prioridade("alta")

tarefa = Tarefa("Titulo1", "Estudos", prioridadeAlta)


