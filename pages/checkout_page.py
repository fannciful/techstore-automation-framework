"""Сторінки оформлення замовлення Swag Labs (усі три кроки)."""
import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object процесу оформлення покупки."""

    # Крок 1: інформація про покупця
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    # Крок 2: огляд замовлення
    OVERVIEW_ITEM_NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")

    # Крок 3: підтвердження
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    @allure.step(
        "Користувач заповнює форму доставки: {first_name} {last_name}, "
        "індекс {postal_code}"
    )
    def fill_shipping_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> "CheckoutPage":
        self.type(self.FIRST_NAME_INPUT, first_name)
        self.type(self.LAST_NAME_INPUT, last_name)
        self.type(self.POSTAL_CODE_INPUT, postal_code)
        return self

    @allure.step("Користувач натискає кнопку «Continue»")
    def click_continue(self) -> "CheckoutPage":
        self.click(self.CONTINUE_BUTTON)
        return self

    @allure.step("Перевірити, що відкрито сторінку огляду замовлення")
    def is_overview_opened(self) -> bool:
        self.wait_for_url_contains("checkout-step-two.html")
        return self.is_visible(self.FINISH_BUTTON)

    @allure.step("Отримати список товарів в огляді замовлення")
    def get_overview_item_names(self):
        return self.get_texts(self.OVERVIEW_ITEM_NAMES)

    @allure.step("Користувач натискає кнопку «Finish»")
    def click_finish(self) -> "CheckoutPage":
        self.click(self.FINISH_BUTTON)
        self.wait_for_url_contains("checkout-complete.html")
        return self

    @allure.step("Отримати фінальне повідомлення")
    def get_complete_message(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("Отримати текст помилки на формі доставки")
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)
