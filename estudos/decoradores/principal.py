"""Decorator básico para demonstrar a execução antes e depois da função."""

from functools import wraps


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
