from Tarefa import Tarefa, TarefaEstudo, TarefaTrabalho, Prioridade, TarefaComPrioridade, ListaTarefas

# tarefas = [
#     Tarefa("Organizar rotina", "estudos", "baixa"),
#     TarefaEstudo("Estudar Python", "alta", "Programação"),
#     TarefaEstudo("Estudar SQL", "media", "Banco de Dados"),
#     TarefaTrabalho("Desenvolver API", "alta", "API de filmes")
# ]

prioridade1 = Prioridade("alta")
prioridade2 = Prioridade("alta")
prioridade3 = Prioridade("baixa")

# print(prioridade1 == prioridade3)

lista = ListaTarefas(["Estudar Python", "Estudar SQL"])

print(len(lista))