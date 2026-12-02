import pytest
from tests.pages.add_transaction_page import AddTransactionPage
from tests.pages.dashboard_page import DashboardPage
from tests.pages.edit_page import EditPage
from tests.pages.history_page import HistoryPage
from tests.pages.login_page import LoginPage
from tests.pages.register_page import RegisterPage

pytestmark = pytest.mark.ui
USER = {"username": "ui_alice@example.com", "password": "Password123!"}


def _register_and_login(driver, base_url, username=USER["username"], password=USER["password"]):
    reg = RegisterPage(driver, base_url).load()
    reg.register(username, password)
    reg.wait_for_url_ends_with("/login")
    login = LoginPage(driver, base_url)
    login.login(username, password)
    login.wait_for_url_ends_with("/")


def test_unauthenticated_user_redirected_to_login(driver, live_server):
    dashboard = DashboardPage(driver, live_server).load()
    dashboard.wait_for_url_ends_with("/login")
    assert LoginPage(driver, live_server).heading_text() == "Log in"


def test_register_and_login_workflow(driver, live_server):
    _register_and_login(driver, live_server)
    dashboard = DashboardPage(driver, live_server)
    assert "Expense Tracker" in dashboard.heading_text()
    assert dashboard.balance_text() == "₹0"
    assert dashboard.income_text() == "₹0"
    assert dashboard.expense_text() == "₹0"


def test_invalid_login_stays_on_login_page(driver, live_server):
    login = LoginPage(driver, live_server).load()
    login.login("nobody@example.com", "WrongPass!")
    assert login.heading_text() == "Log in"
    assert driver.current_url.endswith("/login")


def test_add_income_and_expense_updates_dashboard_totals(driver, live_server):
    _register_and_login(driver, live_server)
    dashboard = DashboardPage(driver, live_server)
    dashboard.go_to_add_transaction()
    add_page = AddTransactionPage(driver, live_server)
    add_page.submit_transaction(5000, "Salary", "income", date="2026-12-01", note="Monthly pay")
    add_page.wait_for_url_ends_with("/")
    dashboard.go_to_add_transaction()
    add_page.submit_transaction(1250.5, "Groceries", "expense", date="2026-12-02", note="Supermarket")
    add_page.wait_for_url_ends_with("/")
    assert dashboard.income_text() == "₹5000.0"
    assert dashboard.expense_text() == "₹1250.5"
    assert dashboard.balance_text() == "₹3749.5"
    recent = " | ".join(dashboard.recent_transactions_text())
    assert "Salary" in recent and "Groceries" in recent


def test_edit_and_delete_transaction_in_history(driver, live_server):
    _register_and_login(driver, live_server)
    dashboard = DashboardPage(driver, live_server)
    dashboard.go_to_add_transaction()
    AddTransactionPage(driver, live_server).submit_transaction(200, "Coffee", "expense", date="2026-12-01")
    dashboard.wait_for_url_ends_with("/")
    dashboard.go_to_history()
    history = HistoryPage(driver, live_server)
    assert any("Coffee" in row for row in history.row_texts())
    history.click_edit_for_row(0)
    EditPage(driver, live_server).update_transaction(amount=350, category="Dinner", note="Team meal")
    assert "Transaction updated Successfully!" in history.flash_message()
    assert any("Dinner" in row and "₹350.00" in row for row in history.row_texts())
    history.click_delete_for_row(0)
    assert "Transaction deleted successfully" in history.flash_message()
    assert history.has_no_transactions_message()


def test_logout_prevents_access_to_dashboard(driver, live_server):
    _register_and_login(driver, live_server)
    assert "Expense Tracker" in DashboardPage(driver, live_server).heading_text()
    driver.get(f"{live_server}/logout")
    DashboardPage(driver, live_server).wait_for_url_ends_with("/login")
    DashboardPage(driver, live_server).load()
    DashboardPage(driver, live_server).wait_for_url_ends_with("/login")
