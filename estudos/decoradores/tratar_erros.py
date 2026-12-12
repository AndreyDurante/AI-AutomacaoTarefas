"""Decorator para capturar tipos de exceção escolhidos pelo usuário."""

from functools import wraps


def tratar_erros(*excecoes):
    if not excecoes:
        raise ValueError("Informe pelo menos uma exceção")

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
