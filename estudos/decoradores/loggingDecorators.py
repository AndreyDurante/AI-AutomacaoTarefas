import logging
from functools import wraps

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def registrar_log(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        logging.info(f"Iniciando {funcao.__name__}")
        try:
            resultado = funcao(*args, **kwargs)
            logging.info(f"{funcao.__name__} executada com sucesso")
        except Exception as erro:
            logging.error(f"Erro ao executar a {funcao.__name__}: {erro}")
            raise 

        logging.info(f"Finalizando {funcao.__name__}")

        return resultado

    return wrapper

@registrar_log
def criar_tarefa(titulo):
    print(f"Tarefa '{titulo}' criada!")
    return True

criar_tarefa("Estudar Python")