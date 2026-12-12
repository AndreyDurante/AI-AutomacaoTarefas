import time
from functools import wraps

def medir_tempo(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()
        try:
            resultado = funcao(*args, **kwargs)
        except Exception as erro:
            print(f"A {funcao.__name__} retornou erro: {erro}")
            raise
        finally:
            fim = time.perf_counter()
            tempo_total = fim - inicio
            print(f"Tempo de execução: {tempo_total:.2f} segundos")
        return resultado
    return wrapper

@medir_tempo
def funcao_tempo():
    time.sleep(2)
    return "Concluído"

resultado = funcao_tempo()
print(resultado)
