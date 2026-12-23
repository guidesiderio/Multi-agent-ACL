import pytest

import agents
import models
import tools


class FakeTavily:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def search(self, topic, **kwargs):
        self.calls.append((topic, kwargs))
        return self.response


RESULTS = [
    {"title": "Local A", "url": "https://a.example", "content": "Jardim"},
    {"title": "Local B", "url": "https://b.example", "content": "Salão"},
]
RESULTS_TEXT = "Local A\nhttps://a.example\nJardim\n\nLocal B\nhttps://b.example\nSalão"


@pytest.mark.parametrize(
    ("response", "expected"),
    [
        ({"results": RESULTS}, RESULTS_TEXT),
        ({"answer": "Dois locais.", "results": RESULTS}, f"Resumo: Dois locais.\n\n{RESULTS_TEXT}"),
        ({"answer": None, "results": []}, "Nenhum resultado encontrado."),
    ],
    ids=["resultados", "resumo", "vazio"],
)
def test_search_web(monkeypatch, response, expected):
    client = FakeTavily(response)
    monkeypatch.setattr(tools, "TavilyClient", lambda: client)

    assert tools.search_web.invoke({"topic": "locais"}) == expected
    assert client.calls == [("locais", {"max_results": 5, "include_answer": True})]


def test_reset_agent_clients_clears_every_cache(monkeypatch):
    monkeypatch.setattr(models, "init_chat_model", lambda name: object())
    monkeypatch.setattr(tools, "TavilyClient", object)
    monkeypatch.setattr(agents, "create_agent", lambda **kwargs: object())
    getters = [
        agents.get_subagent1,
        agents.get_subagent2,
        models.get_openai_model,
        tools.get_tavily_client,
    ]
    before = [getter() for getter in getters]
    assert [getter() for getter in getters] == before

    agents.reset_agent_clients()

    assert [getter.cache_info().currsize for getter in getters] == [0, 0, 0, 0]
    assert all(getter() is not old for getter, old in zip(getters, before))
