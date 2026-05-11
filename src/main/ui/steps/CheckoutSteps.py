import allure
from playwright.sync_api import Page

from src.main.ui.pages.checkout_page import CheckoutPage


class CheckoutSteps:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_page = CheckoutPage(page)

    @allure.step("Начало оформления заказа")
    def checkout(self, first_name: str, last_name: str, postal_code: str):
        self.checkout_page.checkout(first_name, last_name, postal_code)

    @allure.step("Завершение оформления заказа")
    def checkout_finish(self):
        self.checkout_page.checkout_finish()
        return self

    @allure.step("Получение текста ошибки")
    def get_error_message(self) -> str:
        return self.checkout_page.get_error_message()

    @allure.step("Получение текста успешного оформления")
    def get_success_message(self) -> str:
        return self.checkout_page.get_success_message()

    @allure.step("Получение суммы товаров после continue")
    def get_total_after_continue(self) -> float:
        return self.checkout_page.get_total_after_continue()
