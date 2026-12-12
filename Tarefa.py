"""Compatibilidade com os exemplos antigos que importavam de ``Tarefa``.

As implementações agora ficam organizadas no pacote ``estudos``.
"""

from estudos.poo import (
    IteradorTarefas,
    ListaTarefas,
    Prioridade,
    Tarefa,
    TarefaComPrioridade,
    TarefaEstudo,
    TarefaTrabalho,
)

__all__ = [
    "IteradorTarefas",
    "ListaTarefas",
    "Prioridade",
    "Tarefa",
    "TarefaComPrioridade",
    "TarefaEstudo",
    "TarefaTrabalho",
]
