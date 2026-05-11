import allure
from playwright.sync_api import Page, expect

from src.main.ui.pages.catalog_page import CatalogPage


class CatalogSteps:
    def __init__(self, page: Page):
        self.page = page
        self.catalog_page = CatalogPage(page)

    @allure.step("Логинимся пользователем {username}")
    def login(self, username: str, password: str):
        self.catalog_page.login(username, password)
        return self

    @allure.step("Добавляем товар {product} в корзину")
    def add_to_cart(self, product: str):
        button = self.catalog_page.add_to_cart(product)
        expect(button).to_have_text("Remove")
        return self

    @allure.step("Удаляем товар {product} из корзины")
    def remove_from_cart(self, product: str):
        button = self.catalog_page.remove_from_cart(product)
        expect(button).to_have_text("Add to cart")
        return self

    @allure.step("Сортируем товары по {option}")
    def sort_items(self, option: str):
        self.catalog_page.sort_items(option)
        return self

    @allure.step("Получаем количество товаров в каталоге")
    def get_products_count(self) -> int:
        return self.catalog_page.get_product_count()

    @allure.step("Получаем список названий товаров")
    def get_products_names(self) -> list[str]:
        return self.catalog_page.get_product_names()

    @allure.step("Получаем список цен товаров")
    def get_products_prices(self) -> list[float]:
        return self.catalog_page.get_product_prices()

    @allure.step("Получаем количество товаров в корзине")
    def get_cart_count(self) -> int:
        return self.catalog_page.get_cart_count()

    @allure.step("Открываем детали товара {product}")
    def open_product_details(self, product: str):
        return self.catalog_page.open_product_details(product)

    @allure.step("Логаут")
    def logout(self):
        self.catalog_page.logout()
        return self
