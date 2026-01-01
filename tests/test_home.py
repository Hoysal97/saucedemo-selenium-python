from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_home_page_title(setup, config):
    login = LoginPage(setup)
    home = HomePage(setup)

    login.login(config["username"], config["password"])
    assert home.is_home_page_displayed()