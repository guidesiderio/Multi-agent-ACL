# Multi-Agent Wedding Planner

Exemplo de estudo com LangChain: um agente principal delega buscas na web a dois subagentes e monta um plano de casamento. Fluxo e cache em `docs/arquitetura.md`.

## Comandos

- Instalar: `uv sync`
- Interface web: `uv run streamlit run app.py`
- Terminal: `uv run python main.py`
- Formatação: `uvx ruff format --check --line-length 100 .` (o repositório não tem configuração do Ruff; sem a opção, ele usa 88 colunas e reformata arquivos que já estão certos)
- Não há testes automatizados. Gerar um plano gasta cota paga da OpenAI e da Tavily; para conferir só a interface, use `streamlit.testing.v1.AppTest` sem clicar em "Generate wedding plan".

## Armadilhas

- `uv run multi-agent-acl` só imprime uma saudação: é o modelo gerado pelo uv, não o aplicativo.
- Não importe `main.py`: ele roda no nível do módulo, chama `input()` e depois a API.
- Os módulos da raiz (`agents.py`, `tools.py`, `models.py`) não fazem parte do pacote em `src/`. Rode os comandos na raiz e não instale `openai-agents`, que também usa o nome `agents`.
- Para trocar o modelo, altere `models.py` e `MODEL_NAME` em `app.py`. O segundo só muda o texto da tela.
- Um cliente novo em cache precisa entrar em `reset_agent_clients()`; senão, "Refresh agent clients" mantém a chave antiga.
- A dependência `tavily` não é o SDK oficial, que se chama `tavily-python`. Os dois instalam o módulo `tavily`, então não mantenha ambos.
- `.streamlit/secrets.toml` é lido pelo app, mas não está no `.gitignore`. Não o adicione a um commit.

## Publicação

A branch principal é `master`. Não há workflow no repositório: o push nela não dispara testes nem deploy.
