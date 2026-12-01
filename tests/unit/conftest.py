import importlib
import sys

import pytest
from flask import template_rendered

from tests.unit.helpers import login, register


@pytest.fixture
def app_module(tmp_path, monkeypatch):
    """Import app.py fresh so its SQLite file lives in a throwaway folder."""
    monkeypatch.chdir(tmp_path)
    sys.modules.pop("app", None)
    module = importlib.import_module("app")
    module.app.config["TESTING"] = True
    yield module
    sys.modules.pop("app", None)


@pytest.fixture
def client(app_module):
    return app_module.app.test_client()


@pytest.fixture
def second_client(app_module):
    """A separate browser session (its own cookies) for multi-user tests."""
    return app_module.app.test_client()


@pytest.fixture
def logged_in_client(client):
    register(client)
    login(client)
    return client


@pytest.fixture
def captured(app_module):
    """Records (template, context) for each render, so tests can read totals."""
    recorded = []

    def record(sender, template, context, **extra):
        recorded.append((template, context))

    template_rendered.connect(record, app_module.app)
    yield recorded
    template_rendered.disconnect(record, app_module.app)
