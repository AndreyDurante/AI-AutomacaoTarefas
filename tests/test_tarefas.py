import sqlite3

import pytest

import tarefas
import validacoes


@pytest.fixture
def banco_temporario(tmp_path, monkeypatch):
    caminho = tmp_path / "tarefas.db"

    def conectar():
        con = sqlite3.connect(caminho)
        cur = con.cursor()
        return con, cur

    with sqlite3.connect(caminho) as con:
        con.execute(
            """CREATE TABLE tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL UNIQUE,
                categoria TEXT NOT NULL CHECK (categoria IN ('estudos', 'trabalhos')),
                prioridade TEXT NOT NULL CHECK (prioridade IN ('alta', 'media', 'baixa')),
                concluida INTEGER DEFAULT 0 CHECK (concluida IN (0, 1))
            )"""
        )

    monkeypatch.setattr(tarefas, "conectarBanco", conectar)
    monkeypatch.setattr(validacoes, "conectarBanco", conectar)
    return conectar


@pytest.mark.parametrize("categoria", ["estudos", " TRABALHOS "])
def test_validar_categoria_aceita_valores_permitidos(categoria):
    assert validacoes.validarCategoria(categoria) == (True, "")


def test_validar_categoria_rejeita_valor_desconhecido():
    valido, mensagem = validacoes.validarCategoria("lazer")
    assert not valido
    assert mensagem


@pytest.mark.parametrize("prioridade", ["alta", " MEDIA ", "baixa"])
def test_validar_prioridade_aceita_valores_permitidos(prioridade):
    assert validacoes.validarPrioridade(prioridade) == (True, "")


@pytest.mark.parametrize("titulo", ["", "   "])
def test_validar_titulo_rejeita_vazio(titulo):
    valido, mensagem = validacoes.validarTitulo(titulo)
    assert not valido
    assert mensagem


def test_criar_tarefa_normaliza_campos_e_lista_registro(banco_temporario):
    resultado = tarefas.criarTarefa("  Estudar Python  ", " ESTUDOS ", " Alta ")

    assert "Tarefa criada com sucesso" in resultado
    assert tarefas.listarTarefas() == [(1, "Estudar Python", "estudos", "alta", 0)]


def test_criar_tarefa_rejeita_titulo_duplicado(banco_temporario):
    tarefas.criarTarefa("Estudar Python", "estudos", "alta")

    resultado = tarefas.criarTarefa("Estudar Python", "trabalhos", "baixa")

    assert "título" in resultado.lower()
    assert len(tarefas.listarTarefas()) == 1


def test_atualizar_tarefa_alterna_status(banco_temporario):
    tarefas.criarTarefa("Estudar Python", "estudos", "alta")

    tarefas.atualizarTarefa(1)
    assert tarefas.listarTarefas()[0][4] == 1
    tarefas.atualizarTarefa(1)
    assert tarefas.listarTarefas()[0][4] == 0


def test_excluir_tarefa_remove_registro(banco_temporario):
    tarefas.criarTarefa("Estudar Python", "estudos", "alta")

    tarefas.excluirTarefa(1)

    assert tarefas.listarTarefas() == []


@pytest.mark.parametrize("operacao", [tarefas.atualizarTarefa, tarefas.excluirTarefa])
def test_operacoes_em_id_inexistente_informam_nao_encontrada(banco_temporario, operacao):
    assert operacao(999) == "Tarefa não encontrada"
