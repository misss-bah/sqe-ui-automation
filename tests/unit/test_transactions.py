import pytest

from tests.unit.helpers import add_transaction, db_rows, flashes, login, register

pytestmark = pytest.mark.unit

COLUMNS = "SELECT amount, category, type, date, note FROM transactions"


def test_add_transaction_saves_row_and_redirects(logged_in_client):
    resp = add_transaction(logged_in_client, 12.5, category="lunch", note="tacos")
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/")
    assert db_rows(COLUMNS) == [(12.5, "lunch", "expense", "2026-12-01", "tacos")]


@pytest.mark.parametrize("amount", [0, 0.01, 999999999.99])  # boundary amounts
def test_add_transaction_accepts_boundary_amounts(logged_in_client, amount):
    add_transaction(logged_in_client, amount)
    assert db_rows("SELECT amount FROM transactions") == [(amount,)]


def test_add_transaction_non_numeric_amount_is_not_validated(logged_in_client):
    # Known gap: the server calls float() directly, so bad input crashes (HTTP 500).
    with pytest.raises(ValueError):
        add_transaction(logged_in_client, "abc")


def test_edit_updates_transaction(logged_in_client):
    add_transaction(logged_in_client, 100, category="food")
    resp = logged_in_client.post("/edit/1", data={
        "amount": "250", "category": "groceries", "type": "expense",
        "date": "2026-12-02", "note": "weekly shop",
    })
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/history")
    assert "Transaction updated Successfully!" in flashes(logged_in_client)
    assert db_rows(COLUMNS) == [(250.0, "groceries", "expense", "2026-12-02", "weekly shop")]


def test_edit_missing_transaction_redirects_with_message(logged_in_client):
    resp = logged_in_client.get("/edit/999")
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/history")
    assert "Transaction not found." in flashes(logged_in_client)


def test_delete_removes_transaction(logged_in_client):
    add_transaction(logged_in_client, 50)
    resp = logged_in_client.get("/delete/1")
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/history")
    assert "Transaction deleted successfully" in flashes(logged_in_client)
    assert db_rows("SELECT id FROM transactions") == []


def test_history_shows_only_own_transactions(logged_in_client, second_client):
    add_transaction(logged_in_client, 10, category="secret-category")
    register(second_client, username="bob@example.com")
    login(second_client, username="bob@example.com")
    resp = second_client.get("/history")
    assert b"secret-category" not in resp.data


def test_cannot_edit_or_delete_another_users_transaction(logged_in_client, second_client):
    add_transaction(logged_in_client, 10, category="alice-only")
    register(second_client, username="bob@example.com")
    login(second_client, username="bob@example.com")

    resp = second_client.get("/edit/1")
    assert resp.headers["Location"].endswith("/history")
    assert "Transaction not found." in flashes(second_client)

    second_client.get("/delete/1")
    assert db_rows("SELECT category FROM transactions") == [("alice-only",)]
