# Arquitetura

```text
Briefing (app.py ou main.py)
  -> agente principal
       -> delegate_to_subagent1 -> subagente 1 -> search_web -> Tavily
       -> delegate_to_subagent2 -> subagente 2 -> search_web -> Tavily
  -> plano final
```

O agente principal não pesquisa: suas únicas ferramentas são as duas de delegação. Cada subagente é um agente completo, com acesso a `search_web`, e devolve a resposta como texto para o principal montar o plano. Os três usam o modelo `gpt-5-nano`, definido em `models.py`.

## Do briefing ao prompt

Na interface web, `build_requirements()` transforma o formulário em texto estruturado e acrescenta as seções esperadas no plano. No terminal, vale o texto digitado. Nos dois casos, o resultado entra no marcador `{requirements}` de `WEDDING_PLANNER_AGENT_PROMPT`, que é o prompt de sistema do agente principal.

## Busca

`search_web` pede à Tavily até cinco resultados e um resumo (`max_results=5`, `include_answer=True`). O subagente recebe o resumo seguido de título, endereço e conteúdo de cada resultado.

## Chaves e cache

O modelo, o cliente da Tavily e os subagentes são criados no primeiro uso e guardados com `functools.lru_cache`. Por isso, importar `agents.py` não exige chave nem faz chamada de rede.

Uma chave nova só passa a valer depois de limpar esse cache com `reset_agent_clients()`. A interface web guarda também o modelo e as ferramentas de delegação em `st.cache_resource`; o botão "Refresh agent clients" limpa os dois.

As chaves da barra lateral têm prioridade sobre as do ambiente e do `.env`. Os secrets do Streamlit só são usados quando a variável ainda não está definida.
