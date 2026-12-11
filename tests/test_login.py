"""Тести авторизації."""
import allure

from pages.login_page import LoginPage
from utils.config import Messages, Users
from utils.data_generator import random_password


@allure.epic("TechStore")
@allure.feature("Авторизація")
class TestLogin:

    @allure.story("Успішний вхід")
    @allure.title("Вхід стандартного користувача з валідними даними")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_login(self, login_page: LoginPage):
        inventory = login_page.login(Users.STANDARD, Users.PASSWORD)
        with allure.step("Перевірити, що відкрито каталог «Products»"):
            assert inventory.is_opened()
            assert inventory.get_title() == "Products"

    @allure.story("Невдалий вхід")
    @allure.title("Заблокований користувач не може увійти")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_out_user(self, login_page: LoginPage):
        login_page.login(Users.LOCKED_OUT, Users.PASSWORD)
        with allure.step("Перевірити повідомлення про блокування"):
            assert login_page.get_error_message() == Messages.LOCKED_OUT

    @allure.story("Невдалий вхід")
    @allure.title("Вхід із неправильним паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_wrong_password(self, login_page: LoginPage):
        login_page.login(Users.STANDARD, random_password())
        with allure.step("Перевірити повідомлення про невірні дані"):
            assert (
                login_page.get_error_message() == Messages.WRONG_CREDENTIALS
            )

    @allure.story("Валідація форми")
    @allure.title("Вхід із порожнім логіном")
    @allure.severity(allure.severity_level.NORMAL)
    def test_empty_username(self, login_page: LoginPage):
        login_page.enter_password(Users.PASSWORD).click_login()
        with allure.step("Перевірити повідомлення «Username is required»"):
            assert (
                login_page.get_error_message() == Messages.USERNAME_REQUIRED
            )
