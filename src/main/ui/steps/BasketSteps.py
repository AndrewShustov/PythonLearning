import allure
from playwright.sync_api import Page

from src.main.ui.pages.basket_page import BasketPage


class BasketSteps:
    def __init__(self, page: Page):
        self.page = page
        self.basket_page = BasketPage(page)

    @allure.step("Открытие корзины")
    def open_cart(self):
        self.basket_page.open_cart()
        return self

    @allure.step("Проверка наличия товара {product} в корзине")
    def check_item_in_cart(self, product: str):
        self.basket_page.check_item_in_cart(product)
        return self

    @allure.step("Проверка отсутствия товара {product} в корзине")
    def check_item_not_in_cart(self, product: str):
        self.basket_page.check_item_not_in_cart(product)
        return self

    @allure.step("Чекаут")
    def checkout(self):
        self.basket_page.checkout()
        return self

    @allure.step("Удаление товара {product} из корзины")
    def remove_item(self, product: str):
        self.basket_page.remove_item(product)
        return self

    @allure.step("Получение списка названий товаров в корзине")
    def get_items(self) -> list[str]:
        return self.basket_page.get_items()

    @allure.step("Получение общей суммы товаров в корзине")
    def get_items_total_price(self) -> float:
        return self.basket_page.get_items_total_price()
