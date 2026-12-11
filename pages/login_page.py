"""Сторінка входу Swag Labs."""
import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from utils.config import BASE_URL


class LoginPage(BasePage):
    """Page Object сторінки логіну."""

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    @allure.step("Користувач відкриває сторінку входу")
    def open(self) -> "LoginPage":
        self.open_url(BASE_URL)
        self.find(self.LOGIN_BUTTON)
        return self

    @allure.step("Користувач вводить логін {username}")
    def enter_username(self, username: str) -> "LoginPage":
        self.type(self.USERNAME_INPUT, username)
        return self

    @allure.step("Користувач вводить пароль")
    def enter_password(self, password: str) -> "LoginPage":
        self.type(self.PASSWORD_INPUT, password)
        return self

    @allure.step("Користувач натискає кнопку «Увійти»")
    def click_login(self) -> None:
        self.click(self.LOGIN_BUTTON)

    @allure.step("Користувач входить у систему як {username}")
    def login(self, username: str, password: str) -> InventoryPage:
        """Повний сценарій входу; повертає сторінку каталогу."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return InventoryPage(self.driver)

    @allure.step("Отримати текст повідомлення про помилку")
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)
