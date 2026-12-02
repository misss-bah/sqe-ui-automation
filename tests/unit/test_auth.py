import pytest

from tests.unit.helpers import USER, db_rows, flashes, login, register

pytestmark = pytest.mark.unit


def test_register_creates_user_and_redirects_to_login(client):
    resp = register(client)
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/login")
    assert flashes(client) == ["Registration successful! Please log in."]
    assert db_rows("SELECT username FROM users") == [(USER["username"],)]


def test_register_stores_a_hashed_password(client):
    register(client)
    stored = db_rows("SELECT password FROM users")[0][0]
    assert stored != USER["password"]
    assert stored.startswith(("scrypt:", "pbkdf2:"))


def test_register_duplicate_username_is_rejected(client):
    register(client)
    resp = register(client)
    assert resp.status_code == 200  # form shown again, no redirect
    assert "Username already exists." in flashes(client)
    assert len(db_rows("SELECT id FROM users")) == 1


def test_login_valid_credentials_sets_session(client):
    register(client)
    resp = login(client)
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/")
    with client.session_transaction() as sess:
        assert sess["username"] == USER["username"]
        assert "user_id" in sess


def test_login_wrong_password_is_rejected(client):
    register(client)
    resp = login(client, password="wrong-password")
    assert resp.status_code == 200
    assert "Invalid login credentials." in flashes(client)
    with client.session_transaction() as sess:
        assert "user_id" not in sess


def test_login_unknown_user_is_rejected(client):
    resp = login(client, username="ghost@example.com")
    assert resp.status_code == 200
    assert "Invalid login credentials." in flashes(client)


def test_login_empty_password_is_rejected(client):  # boundary
    register(client)
    resp = login(client, password="")
    assert resp.status_code == 200
    with client.session_transaction() as sess:
        assert "user_id" not in sess


def test_logout_clears_session(client):
    register(client)
    login(client)
    resp = client.get("/logout")
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/login")
    with client.session_transaction() as sess:
        assert "user_id" not in sess


@pytest.mark.parametrize("path", ["/", "/add", "/history", "/edit/1", "/delete/1"])
def test_protected_routes_redirect_anonymous_users(client, path):
    resp = client.get(path)
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/login")
