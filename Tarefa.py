from functools import wraps
from abc import ABC, abstractmethod

class Tarefa(ABC):
    def __init__(self, titulo, categoria, prioridade):
        self.titulo = titulo
        self.categoria = categoria
        self.prioridade = prioridade
        self.concluida = False

    @property
    def prioridade(self):
        return self._prioridade

    @prioridade.setter
    def prioridade(self, prioridadeNova):
        prioridadeNova = prioridadeNova.strip().lower()
        if prioridadeNova not in ["baixa", "media", "alta"]:
            raise ValueError("Prioridade inválida")
        self._prioridade = prioridadeNova
    
    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, categoriaNova):
        categoriaNova = categoriaNova.strip().lower()
        if categoriaNova not in ["estudos", "trabalhos"]:
            raise ValueError("Categoria inválida")
        self._categoria = categoriaNova

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, tituloNovo):
        if not tituloNovo.strip():
            raise ValueError("Título inválido")
        self._titulo = tituloNovo.strip()
    
    def alternarStatus(self):
        self.concluida = not self.concluida

    def exibirInformacoes(self):
        return f"""
        Título: {self.titulo}
        Categoria: {self.categoria}
        Prioridade: {self.prioridade}
        Concluída: {self.concluida}
        """

    @abstractmethod
    def exibirTipo(self):
        pass

class Prioridade:
    def __init__(self, nome):
        self._nome = nome

    def __str__(self):
        return f"Prioridade: {self._nome}"

    def __repr__(self):
        return f"Prioridade: ('{self._nome}')"

    def __eq__(self, value):
        if not isinstance(value, Prioridade):
            return False
        return self._nome == value._nome

    

    def exibirPrioridade(self):
        return self._nome
    
class TarefaTrabalho(Tarefa):
    def __init__(self, titulo, prioridade, projeto):
        super().__init__(titulo, "trabalhos", prioridade)
        self._projeto = projeto

    def exibirTipo(self):
        return "Tarefa relacionada ao trabalho"

class TarefaEstudo(Tarefa):
    def __init__(self, titulo, prioridade, materia):
        super().__init__(titulo, "estudos", prioridade)
        self._materia = materia

    def exibirTipo(self):
        return "Tarefa relacionada aos estudos"

class TarefaComPrioridade:
    def __init__(self, titulo, prioridade):
        self._titulo = titulo
        self.prioridade = prioridade

    

    @property
    def prioridade(self):
        return self._prioridade

    @prioridade.setter
    def prioridade(self, prioridadeNova):
        if not isinstance(prioridadeNova, Prioridade):
            raise ValueError("Prioridade precisa ser um objeto")
        self._prioridade = prioridadeNova

    def exibirInformacoes(self):
        return f"Título da tarefa: {self._titulo} e a sua prioridade: {self._prioridade.exibirPrioridade()}"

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
        novaLista = self.tarefas + other.tarefas
        return ListaTarefas(novaLista)

    def __bool__(self):
        if self.tarefas:
            return True
        return False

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
        return iter(self.tarefas)

    def __next__(self):
        if self.indice >= len(self.tarefas):
            raise StopIteration
        tarefa = self.tarefas[self.indice]
        self.indice += 1
        return tarefa

def meu_decorator(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        print("Inicializando função")
        resultado = funcao(*args, **kwargs)
        print("Terminando função")
        return resultado
    return wrapper

@meu_decorator
def estudar(linguagem, horas):
    return f"Estudando {linguagem} por {horas} horas"

def decorator_repetir(repeticoes):
    def decorator(funcao):
        @wraps(funcao)
        def wrapper(*args, **kwargs):
            if repeticoes < 1:
                raise ValueError("A quantidade de repetições deve ser maior que zero")
            print("Inicializando função")
            for i in range(repeticoes):
                resultado = funcao(*args, **kwargs)
            print("Terminando função")
            return resultado
        return wrapper
    return decorator

@decorator_repetir(3)
def estudar():
    print("Teste")

print(estudar())

def tratar_erros(*excecoes):

    if not excecoes:
        raise ValueError("Informe pelo menos uma exceções")

    def decorator(funcao):

        @wraps(funcao)
        def wrapper(*args, **kwargs):

            try:
                return funcao(*args, **kwargs)
            except excecoes as erro:
                print(f"Erro: {erro}")
                return None

        return wrapper

    return decorator