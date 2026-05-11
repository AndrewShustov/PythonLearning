from playwright.sync_api import expect

from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.pages.login_page import LoginPage
from src.main.ui.steps.CatalogSteps import CatalogSteps
from src.main.ui.steps.LoginSteps import LoginSteps


def test_auth(page):
    steps = LoginSteps(page)
    steps.open_login_page().login("standard_user", "secret_sauce")

    catalog = CatalogPage(page)
    assert catalog.get_product_count() > 0, "Ожидаем товары на странице каталога"
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_unsuccessful_auth(page):
    steps = LoginSteps(page)
    steps.open_login_page().login("locked_out_user", "secret_sauce")

    error = steps.login_page.get_error_text()
    assert "Epic sadface: Sorry, this user has been locked out." in error, "Ожидаем сообщение об ошибке"


def test_logout(page):
    login_steps = LoginSteps(page)
    catalog_steps = CatalogSteps(page)

    login_steps.open_login_page().login("standard_user", "secret_sauce")
    assert catalog_steps.get_products_count() > 0, "Ожидаем товары на странице каталога"

    catalog_steps.logout()
    assert page.url == login_steps.LOGIN_URL


def test_logout_for_visual_user(page):
    login_steps = LoginSteps(page)
    catalog_steps = CatalogSteps(page)

    login_steps.open_login_page().login("standard_user", "secret_sauce")
    assert catalog_steps.get_products_count() > 0, "Ожидаем товары на странице каталога"
    
    catalog_steps.logout()
    assert page.url == login_steps.LOGIN_URL
