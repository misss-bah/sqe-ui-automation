import pytest

from tests.unit.helpers import add_transaction, login, register

pytestmark = pytest.mark.unit


def dashboard_context(captured):
    return [ctx for template, ctx in captured if template.name == "index.html"][-1]


def totals(client, captured):
    client.get("/")
    ctx = dashboard_context(captured)
    return ctx["income"], ctx["expense"], ctx["balance"]


def test_new_user_totals_are_zero(logged_in_client, captured):
    assert totals(logged_in_client, captured) == (0, 0, 0)


def test_balance_is_income_minus_expense(logged_in_client, captured):
    add_transaction(logged_in_client, 10000, category="salary", type_="income")
    add_transaction(logged_in_client, 2500, category="food", type_="expense")
    assert totals(logged_in_client, captured) == (10000, 2500, 7500)


def test_balance_can_be_negative(logged_in_client, captured):
    add_transaction(logged_in_client, 5666, type_="expense")
    assert totals(logged_in_client, captured) == (0, 5666, -5666)


def test_balance_is_zero_when_income_equals_expense(logged_in_client, captured):  # boundary
    add_transaction(logged_in_client, 300, type_="income")
    add_transaction(logged_in_client, 300, type_="expense")
    assert totals(logged_in_client, captured)[2] == 0


def test_totals_ignore_other_users(logged_in_client, second_client, captured):
    add_transaction(logged_in_client, 999, type_="income")
    register(second_client, username="bob@example.com")
    login(second_client, username="bob@example.com")
    assert totals(second_client, captured) == (0, 0, 0)
