import pytest

from src.main.ui.pages.basket_page import BasketPage
from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.pages.checkout_page import CheckoutPage
from src.main.ui.steps.BasketSteps import BasketSteps
from src.main.ui.steps.CatalogSteps import CatalogSteps
from src.main.ui.steps.CheckoutSteps import CheckoutSteps


def test_add_item_and_check_in_cart(page):
    catalog_steps = CatalogSteps(page)
    basket_steps = BasketSteps(page)

    catalog_steps.login("standard_user", "secret_sauce")
    catalog_steps.add_to_cart("Sauce Labs Backpack")
    basket_steps.open_cart()
    basket_steps.check_item_in_cart("Sauce Labs Backpack")


def test_add_multi_item_and_check_in_cart(page):
    catalog_steps = CatalogSteps(page)
    basket_steps = BasketSteps(page)

    catalog_steps.login("standard_user", "secret_sauce")
    catalog_steps.add_to_cart("Sauce Labs Fleece Jacket")
    catalog_steps.add_to_cart("Sauce Labs Bolt T-Shirt")

    basket_steps.open_cart()
    basket_steps.check_item_in_cart("Sauce Labs Fleece Jacket")
    basket_steps.check_item_in_cart("Sauce Labs Bolt T-Shirt")


def test_remove_item_from_cart(page):
    catalog_steps = CatalogSteps(page)
    basket_steps = BasketSteps(page)

    catalog_steps.login("standard_user", "secret_sauce")
    catalog_steps.add_to_cart("Sauce Labs Fleece Jacket")

    basket_steps.open_cart()
    basket_steps.check_item_in_cart("Sauce Labs Fleece Jacket")

    basket_steps.remove_item("Sauce Labs Fleece Jacket")
    basket_steps.check_item_not_in_cart("Sauce Labs Fleece Jacket")


def test_remove_multi_item_from_cart(page):
    catalog_steps = CatalogSteps(page)
    basket_steps = BasketSteps(page)

    catalog_steps.login("standard_user", "secret_sauce")
    catalog_steps.add_to_cart("Sauce Labs Backpack")
    catalog_steps.add_to_cart("Test.allTheThings() T-Shirt (Red)")

    basket_steps.open_cart()
    basket_steps.check_item_in_cart("Sauce Labs Backpack")
    basket_steps.check_item_in_cart("Test.allTheThings() T-Shirt (Red)")

    basket_steps.remove_item("Sauce Labs Backpack")
    basket_steps.remove_item("Test.allTheThings() T-Shirt (Red)")
    basket_steps.check_item_not_in_cart("Sauce Labs Backpack")
    basket_steps.check_item_not_in_cart("Test.allTheThings() T-Shirt (Red)")


def test_e2e_cart(page):
    catalog_steps = CatalogSteps(page)
    basket_steps = BasketSteps(page)
    checkout_steps = CheckoutSteps(page)

    catalog_steps.login("standard_user", "secret_sauce")
    catalog_steps.add_to_cart("Sauce Labs Fleece Jacket")
    catalog_steps.add_to_cart("Sauce Labs Bolt T-Shirt")

    basket_steps.open_cart()
    basket_steps.check_item_in_cart("Sauce Labs Fleece Jacket")
    basket_steps.check_item_in_cart("Sauce Labs Bolt T-Shirt")

    basket_total = basket_steps.get_items_total_price()

    basket_steps.checkout()
    checkout_steps.checkout("Vasily", "Ivanov", "123456")
    checkout_total = checkout_steps.get_total_after_continue()
    assert checkout_total == basket_total

    checkout_steps.checkout_finish()
    assert checkout_steps.get_success_message() == "Thank you for your order!"


def test_checkout_without_items(page):
    catalog_steps = CatalogSteps(page)
    basket_steps = BasketSteps(page)
    checkout_steps = CheckoutSteps(page)
    catalog_steps.login("standard_user", "secret_sauce")
    catalog_steps.add_to_cart("Sauce Labs Fleece Jacket")

    basket_steps.open_cart()
    basket_steps.check_item_in_cart("Sauce Labs Fleece Jacket")
    basket_steps.checkout()
    checkout_steps.checkout("Vasily", "Ivanov", "")

    assert (checkout_steps.get_error_message()) == 'Error: Postal Code is required'
