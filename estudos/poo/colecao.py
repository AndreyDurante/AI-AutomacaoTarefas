"""Exemplos de métodos especiais e iteração em Python."""


class ListaTarefas:
    def __init__(self, tarefas):
        self.tarefas = tarefas

    def __len__(self):
        return len(self.tarefas)

    def __contains__(self, item):
        return item in self.tarefas

    def __iter__(self):
        return iter(self.tarefas)

    def __getitem__(self, key):
        return self.tarefas[key]

    def __setitem__(self, key, value):
        self.tarefas[key] = value

    def __delitem__(self, key):
        del self.tarefas[key]

    def __add__(self, other):
        return ListaTarefas(self.tarefas + other.tarefas)

    def __bool__(self):
        return bool(self.tarefas)

    def __iadd__(self, other):
        self.tarefas.extend(other.tarefas)
        return self

    def __call__(self, mensagem):
        return f"Tarefas: {mensagem}"


class IteradorTarefas:
    def __init__(self, tarefas):
        self.tarefas = tarefas
        self.indice = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.indice >= len(self.tarefas):
            raise StopIteration
        tarefa = self.tarefas[self.indice]
        self.indice += 1
        return tarefa
