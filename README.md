# Multi-Agent Wedding Planner

Planejador de casamentos feito com três agentes de IA. O agente principal recebe o briefing do casal, delega pesquisas na web a dois subagentes e junta as respostas em um plano.

É um projeto de estudo e portfólio, útil para quem quer ver um exemplo pequeno de delegação entre agentes com [LangChain](https://python.langchain.com/). Usa modelo da OpenAI, busca da [Tavily](https://tavily.com/) e interface em Streamlit.

## O que faz

- Recebe o briefing em um formulário web: local, data, convidados, orçamento, estilo, prioridades, restrições e tradições da família.
- Pede ao agente um plano com resumo executivo, recomendações de local e fornecedores, divisão do orçamento, cronograma, riscos e questões em aberto.
- Permite baixar o plano mais recente em Markdown.
- Também roda no terminal, com o briefing em texto livre.

O caminho de uma pergunta entre os agentes está em [docs/arquitetura.md](docs/arquitetura.md).

## Como rodar

Você precisa de Python 3.12 ou mais recente, do [uv](https://docs.astral.sh/uv/) e de chaves de API da OpenAI e da Tavily. Cada plano gerado consome a cota das duas contas.

```bash
git clone https://github.com/guidesiderio/Multi-agent-ACL.git
cd Multi-agent-ACL
uv sync
cp .env.example .env
```

Preencha `OPENAI_API_KEY` e `TAVILY_API_KEY` no `.env`, que o Git ignora. Depois, abra a interface web:

```bash
uv run streamlit run app.py
```

O formulário, em inglês, já vem preenchido com um exemplo. O botão "Generate wedding plan" só fica ativo quando as duas chaves estão disponíveis. Elas também podem vir dos secrets do Streamlit ou da barra lateral. Se trocar uma chave depois de gerar um plano, clique em "Refresh agent clients".

Para usar no terminal:

```bash
uv run python main.py
```

O script confere as duas chaves e para com erro se faltar alguma. Depois, pede os requisitos do casamento, mostra cada etapa no log e imprime a resposta. Aqui o formato do plano depende do que você escrever, porque a lista de seções pedidas só existe na interface web.

## Testes

```bash
uv run pytest
```

Os testes não usam rede, `.env` nem chaves reais.

## Limitações

- O plano é texto gerado por IA. O código não confere preços, disponibilidade nem fontes, então confirme tudo com os fornecedores.
- Os dois subagentes são iguais: mesmo modelo, mesma ferramenta de busca e nenhuma instrução própria. A divisão do trabalho fica a critério do agente principal, que pode até responder sem consultá-los.
- Os planos ficam só na sessão do navegador e somem quando ela termina. A barra lateral lista os quatro últimos, mas só o mais recente pode ser aberto e baixado.
- Uma chave digitada na barra lateral passa a valer para todo o processo do Streamlit, inclusive para outros visitantes. Use esse campo apenas em execução local.
- As moedas do formulário são USD, EUR, GBP, CAD e AUD. Não há opção em real.

## Licença

[MIT](LICENSE).
