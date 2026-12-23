import os
import socket

# Precisa vir antes de importar o projeto: load_dotenv() roda no import.
os.environ["PYTHON_DOTENV_DISABLED"] = "1"
for _name in list(os.environ):
    if _name.startswith(("OPENAI_", "TAVILY_", "LANGSMITH_", "LANGCHAIN_")):
        del os.environ[_name]

import pytest
import streamlit as st

from agents import reset_agent_clients

KEYS = ("OPENAI_API_KEY", "TAVILY_API_KEY")
LOOPBACK = ("127.0.0.1", "::1", "localhost")


@pytest.fixture(autouse=True)
def isolated_environment(monkeypatch):
    """Start without keys, secrets, cached clients or network access."""
    for name in KEYS:
        # O setenv registra o estado original, para desfazer o que o app gravar.
        monkeypatch.setenv(name, "")
        monkeypatch.delenv(name)
    monkeypatch.setattr(st, "secrets", {})

    real_connect = socket.socket.connect
    real_getaddrinfo = socket.getaddrinfo

    def guarded_connect(self, address):
        # No Windows, o asyncio usa uma conexão local para criar o event loop.
        if isinstance(address, tuple) and address[0] not in LOOPBACK:
            pytest.fail("Os testes não podem usar a rede.")
        return real_connect(self, address)

    def guarded_getaddrinfo(host, *args, **kwargs):
        if host not in LOOPBACK:
            pytest.fail("Os testes não podem usar a rede.")
        return real_getaddrinfo(host, *args, **kwargs)

    monkeypatch.setattr(socket.socket, "connect", guarded_connect)
    monkeypatch.setattr(socket, "getaddrinfo", guarded_getaddrinfo)

    reset_agent_clients()
    yield
    reset_agent_clients()
