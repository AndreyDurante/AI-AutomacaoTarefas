"""Decorator que executa uma função um número definido de vezes."""

from functools import wraps


def decorator_repetir(repeticoes):
    if repeticoes < 1:
        raise ValueError("A quantidade de repetições deve ser maior que zero")

    def decorator(funcao):
        @wraps(funcao)
        def wrapper(*args, **kwargs):
            print("Inicializando função")
            resultado = None
            for _ in range(repeticoes):
                resultado = funcao(*args, **kwargs)
            print("Terminando função")
            return resultado

        return wrapper

    return decorator
