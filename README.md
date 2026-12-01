# Organizador de Tarefas

Aplicação de linha de comando em Python para cadastrar e acompanhar tarefas. Os dados são armazenados localmente em um banco SQLite (`tarefas.db`).

## Requisitos

- Python 3.8 ou superior
- Não é necessário instalar dependências externas; o projeto usa módulos da biblioteca padrão (`sqlite3`).

## Como executar

No terminal, entre na pasta do projeto e execute:

```bash
python main.py
```

No Windows, também é possível usar:

```powershell
py main.py
```

O banco e a tabela são criados automaticamente na primeira execução. Execute o programa a partir da pasta do projeto para que ele use o arquivo `tarefas.db` localizado nela.

## Funcionalidades

O menu permite:

1. **Criar tarefa** — informa título, categoria e prioridade. O título deve ser preenchido e não pode se repetir.
2. **Listar tarefas** — exibe ID, título, categoria, prioridade e status.
3. **Concluir/desmarcar tarefa** — alterna o status entre pendente e concluída usando o ID.
4. **Excluir tarefa** — remove uma tarefa usando o ID.
0. **Sair**

Valores aceitos:

| Campo | Valores |
| --- | --- |
| Categoria | `estudos`, `trabalhos` |
| Prioridade | `alta`, `media`, `baixa` |
| Status | Pendente ou concluída |

Categoria e prioridade são normalizadas para minúsculas ao criar uma tarefa. Cada tarefa recebe um ID numérico gerado pelo banco.

## Arquivos do projeto

- `main.py` — menu e interação com o usuário.
- `tarefas.py` — operações de criação, consulta, atualização e exclusão.
- `validacoes.py` — validação dos dados e verificação de títulos duplicados.
- `banco.py` — conexão SQLite e criação da tabela `tarefas`.
- `tarefas.db` — banco de dados local criado e atualizado durante o uso.
