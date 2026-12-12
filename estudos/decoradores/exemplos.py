"""Compatibilidade com imports do módulo antigo ``exemplos``."""

from .principal import estudar, meu_decorator
from .repetir import decorator_repetir
from .tratar_erros import tratar_erros

__all__ = ["decorator_repetir", "meu_decorator", "estudar", "tratar_erros"]
