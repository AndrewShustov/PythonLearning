from playwright.sync_api import Page, expect


class BasketPage:
    URL = "https://www.saucedemo.com/cart.html"

    def __init__(self, page: Page):
        self.page = page
        self.cart_link = page.locator(".shopping_cart_link")
        self.cart_item = page.locator(".cart_item")
        self.error_message = page.locator('[data-test="error"]')
        self.checkout_button = page.locator("#checkout")

    def open_cart(self):
        self.cart_link.click()

    def remove_item(self, product: str):
        item = self.cart_item.filter(has_text=product)
        item.locator("button").click()

    def checkout(self):
        self.checkout_button.click()

    def check_item_in_cart(self, product: str):
        item = self.cart_item.filter(has_text=product)
        expect(item).to_be_visible()

    def get_items(self) -> list[str]:
        return self.cart_item.locator(".inventory_item_name").all_text_contents()

    def get_prices(self) -> list[float]:
        prices_in_cart = self.cart_item.locator('[data-test="inventory-item-price"]').all_text_contents()
        return [float(p.replace("$", "")) for p in prices_in_cart]

    def get_items_total_price(self) -> float:
        prices_in_cart = self.cart_item.locator('[data-test="inventory-item-price"]').all_text_contents()
        return sum([float(p.replace("$", "")) for p in prices_in_cart])

    def check_item_not_in_cart(self, product: str):
        item = self.cart_item.filter(has_text=product)
        expect(item).not_to_be_visible()
