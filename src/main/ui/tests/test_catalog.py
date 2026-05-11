from playwright.sync_api import expect

from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.steps.CatalogSteps import CatalogSteps


def test_count_catalog(page):
    steps = CatalogSteps(page)
    steps.login("standard_user", "secret_sauce")
    assert steps.get_products_count() == 6


def test_sorted_by_name(page):
    steps = CatalogSteps(page)
    steps.login("standard_user", "secret_sauce")

    steps.sort_items("az")
    assert steps.get_products_names() == sorted(steps.get_products_names())


def test_reverse_sorted_by_name(page):
    steps = CatalogSteps(page)
    steps.login("standard_user", "secret_sauce")
    steps.sort_items("az")

    assert steps.get_products_names() == sorted(steps.get_products_names(), reverse=True)


def test_sort_by_price(page):
    steps = CatalogSteps(page)
    steps.login("standard_user", "secret_sauce")

    steps.sort_items("lohi")
    assert steps.get_products_prices() == sorted(steps.get_products_prices())

    steps.sort_items("hilo")
    assert steps.get_products_prices() == sorted(steps.get_products_prices(), reverse=True)


def test_add_to_cart(page):
    steps = CatalogSteps(page)
    steps.login("standard_user", "secret_sauce")

    steps.add_to_cart("Sauce Labs Bike Light")
    assert steps.get_cart_count() == 1


def test_add_onesie_to_cart(auth_page):
    product_card = auth_page.locator(".inventory_item", has_text="Sauce Labs Onesie")
    add_button = product_card.locator("button")

    add_button.click()
    expect(add_button).to_have_text("Remove")
    badge = auth_page.locator(".shopping_cart_badge")
    expect(badge).to_have_text("1")

    add_button.click()
    expect(add_button).to_have_text("Add to cart")
    expect(badge).not_to_be_visible()


def test_product_details_onesie(auth_page):
    product_card = auth_page.locator(".inventory_item", has_text="Sauce Labs Onesie")

    product_name = product_card.locator('[data-test="inventory-item-name"]').inner_text()
    product_price = product_card.locator('[data-test="inventory-item-price"]').inner_text()

    product_card.locator('[data-test="inventory-item-name"]').click()
    detail_name = auth_page.locator('[data-test="inventory-item-name"]').inner_text()
    detail_price = auth_page.locator('[data-test="inventory-item-price"]').inner_text()

    assert detail_name == product_name, "Название товара не совпадает"
    assert detail_price == product_price, "Цена товара не совпадает"


def test_product_details_jacket(auth_page):
    product_card = auth_page.locator(".inventory_item", has_text="Sauce Labs Fleece Jacket")

    product_name = product_card.locator('[data-test="inventory-item-name"]').inner_text()
    product_price = product_card.locator('[data-test="inventory-item-price"]').inner_text()

    product_card.locator('[data-test="inventory-item-name"]').click()
    detail_name = auth_page.locator('[data-test="inventory-item-name"]').inner_text()
    detail_price = auth_page.locator('[data-test="inventory-item-price"]').inner_text()

    assert detail_name == product_name, "Название товара не совпадает"
    assert detail_price == product_price, "Цена товара не совпадает"


def test_remove_item_from_catalog(page):
    catalog = CatalogPage(page)
    catalog.login("standard_user", "secret_sauce")

    remove_button = catalog.remove_from_cart("Test.allTheThings() T-Shirt (Red)")
    expect(remove_button).to_have_text("Add to cart")


def test_remove_onesie_from_catalog(auth_page):
    product_card = auth_page.locator(".inventory_item", has_text="Sauce Labs Onesie")
    product_button = product_card.locator('[data-test="add-to-cart-sauce-labs-onesie"]')
    product_button.click()

    remove_button = product_card.locator('[data-test="remove-sauce-labs-onesie"]')
    assert remove_button.is_visible()
    remove_button.click()

    add_button = product_card.locator('[data-test="add-to-cart-sauce-labs-onesie"]')
    assert add_button.is_visible()
