"""Fixture Manager: налаштування та завершення роботи WebDriver."""
import os

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import Users


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.getenv("BROWSER", "chrome"),
        choices=("chrome", "firefox"),
        help="Браузер для запуску тестів",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=os.getenv("HEADLESS", "false").lower() == "true",
        help="Запуск браузера без графічного інтерфейсу",
    )


def _create_chrome(headless: bool) -> webdriver.Chrome:
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--incognito")
    # Вимикаємо менеджер паролів, щоб спливаюче вікно
    # «Змініть пароль» не блокувало кліки після логіну.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    # У Docker використовується системний Chromium
    if os.getenv("CHROME_BIN"):
        options.binary_location = os.environ["CHROME_BIN"]
    service = ChromeService(executable_path=os.getenv("CHROMEDRIVER_PATH"))
    return webdriver.Chrome(options=options, service=service)


def _create_firefox(headless: bool) -> webdriver.Firefox:
    options = webdriver.FirefoxOptions()
    if headless:
        options.add_argument("-headless")
    driver = webdriver.Firefox(options=options)
    driver.set_window_size(1920, 1080)
    return driver


@pytest.fixture
def driver(request):
    """Створює драйвер перед тестом і закриває його після."""
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    with allure.step(f"Запустити браузер {browser}"):
        if browser == "firefox":
            web_driver = _create_firefox(headless)
        else:
            web_driver = _create_chrome(headless)

    yield web_driver

    with allure.step("Закрити браузер"):
        web_driver.quit()


@pytest.fixture
def login_page(driver) -> LoginPage:
    """Відкрита сторінка входу."""
    return LoginPage(driver).open()


@pytest.fixture
def inventory_page(login_page) -> InventoryPage:
    """Каталог товарів після входу стандартного користувача."""
    page = login_page.login(Users.STANDARD, Users.PASSWORD)
    assert page.is_opened(), "Не вдалося увійти в систему"
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Додає скриншот і URL до звіту Allure у разі падіння тесту."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver is not None:
            allure.attach(
                web_driver.get_screenshot_as_png(),
                name="Скриншот у момент падіння",
                attachment_type=allure.attachment_type.PNG,
            )
            allure.attach(
                web_driver.current_url,
                name="URL у момент падіння",
                attachment_type=allure.attachment_type.TEXT,
            )
