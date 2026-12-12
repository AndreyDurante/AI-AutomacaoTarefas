"""Exemplos de decorators organizados por objetivo."""

from .principal import meu_decorator, estudar
from .repetir import decorator_repetir
from .tratar_erros import tratar_erros

__all__ = ["decorator_repetir", "meu_decorator", "estudar", "tratar_erros"]
