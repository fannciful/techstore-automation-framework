"""Сторінка каталогу товарів Swag Labs."""
from typing import List

import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.cart_page import CartPage


class InventoryPage(BasePage):
    """Page Object сторінки зі списком товарів."""

    PAGE_TITLE = (By.CSS_SELECTOR, "span.title")
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "select.product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    # Шаблон локатора кнопки товару за його назвою
    _ITEM_BUTTON_XPATH = (
        "//div[contains(@class,'inventory_item_name') "
        "and normalize-space()='{name}']"
        "/ancestor::div[contains(concat(' ', normalize-space(@class), ' '),"
        " ' inventory_item ')]//button"
    )

    # Значення опцій сортування
    SORT_NAME_ASC = "az"
    SORT_NAME_DESC = "za"
    SORT_PRICE_ASC = "lohi"
    SORT_PRICE_DESC = "hilo"

    def _item_button(self, product_name: str):
        return (By.XPATH, self._ITEM_BUTTON_XPATH.format(name=product_name))

    @allure.step("Перевірити, що відкрито каталог товарів")
    def is_opened(self) -> bool:
        self.wait_for_url_contains("inventory.html")
        return self.is_visible(self.INVENTORY_LIST)

    @allure.step("Отримати заголовок сторінки")
    def get_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    @allure.step("Користувач додає товар {product_name} до кошика")
    def add_to_cart(self, product_name: str) -> "InventoryPage":
        locator = self._item_button(product_name)
        self.click(locator)
        self.wait.until(
            lambda d: d.find_element(*locator).text.strip() == "Remove",
            message=f"Товар {product_name} не додано до кошика",
        )
        return self

    @allure.step("Користувач видаляє товар {product_name} з кошика")
    def remove_from_cart(self, product_name: str) -> "InventoryPage":
        locator = self._item_button(product_name)
        self.click(locator)
        self.wait.until(
            lambda d: d.find_element(*locator).text.strip() == "Add to cart",
            message=f"Товар {product_name} не видалено з кошика",
        )
        return self

    @allure.step("Отримати кількість товарів на іконці кошика")
    def get_cart_count(self) -> int:
        if not self.is_visible(self.CART_BADGE, timeout=1):
            return 0
        return int(self.get_text(self.CART_BADGE))

    @allure.step("Користувач сортує товари за варіантом {option}")
    def sort_by(self, option: str) -> "InventoryPage":
        self.select_by_value(self.SORT_DROPDOWN, option)
        return self

    @allure.step("Отримати список назв товарів")
    def get_product_names(self) -> List[str]:
        return self.get_texts(self.ITEM_NAMES)

    @allure.step("Отримати список цін товарів")
    def get_product_prices(self) -> List[float]:
        return [
            float(price.replace("$", ""))
            for price in self.get_texts(self.ITEM_PRICES)
        ]

    @allure.step("Користувач переходить до кошика")
    def go_to_cart(self) -> CartPage:
        self.click(self.CART_LINK)
        cart = CartPage(self.driver)
        cart.wait_for_url_contains("cart.html")
        return cart
