"""Сторінка кошика Swag Labs."""
from typing import List

import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    """Page Object сторінки кошика."""

    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    _REMOVE_BUTTON_XPATH = (
        "//div[contains(@class,'inventory_item_name') "
        "and normalize-space()='{name}']"
        "/ancestor::div[contains(concat(' ', normalize-space(@class), ' '),"
        " ' cart_item ')]//button"
    )

    @allure.step("Отримати список товарів у кошику")
    def get_item_names(self) -> List[str]:
        if not self.is_visible(self.CART_ITEM, timeout=2):
            return []
        return self.get_texts(self.CART_ITEM_NAMES)

    @allure.step("Перевірити, що товар {product_name} є в кошику")
    def has_item(self, product_name: str) -> bool:
        return product_name in self.get_item_names()

    @allure.step("Користувач видаляє товар {product_name} у кошику")
    def remove_item(self, product_name: str) -> "CartPage":
        locator = (By.XPATH, self._REMOVE_BUTTON_XPATH.format(name=product_name))
        self.click(locator)
        self.wait_until_invisible(locator)
        return self

    @allure.step("Користувач натискає кнопку «Checkout»")
    def click_checkout(self) -> CheckoutPage:
        self.click(self.CHECKOUT_BUTTON)
        checkout = CheckoutPage(self.driver)
        checkout.wait_for_url_contains("checkout-step-one.html")
        return checkout
