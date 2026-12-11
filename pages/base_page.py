"""Базовий клас для всіх Page Object.

Містить обгортки над стандартними методами Selenium. Уся взаємодія
з елементами виконується лише через WebDriverWait (явні очікування).
"""
from typing import List, Tuple

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from utils.config import DEFAULT_TIMEOUT

Locator = Tuple[str, str]


class BasePage:
    """Базова сторінка з універсальними методами взаємодії."""

    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Відкрити сторінку {url}")
    def open_url(self, url: str) -> None:
        """Відкриває вказану адресу."""
        self.driver.get(url)

    def find(self, locator: Locator) -> WebElement:
        """Шукає елемент, очікуючи його видимості."""
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Елемент {locator} не з'явився за {self.timeout} с",
        )

    def find_all(self, locator: Locator) -> List[WebElement]:
        """Шукає всі видимі елементи за локатором."""
        return self.wait.until(
            EC.visibility_of_all_elements_located(locator),
            message=f"Елементи {locator} не з'явилися за {self.timeout} с",
        )

    def click(self, locator: Locator) -> None:
        """Натискає на елемент після очікування його клікабельності."""
        self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Елемент {locator} не став клікабельним",
        ).click()

    def type(self, locator: Locator, text: str) -> None:
        """Очищає поле та вводить текст."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: Locator) -> str:
        """Повертає текст видимого елемента."""
        return self.find(locator).text.strip()

    def get_texts(self, locator: Locator) -> List[str]:
        """Повертає тексти всіх елементів за локатором."""
        return [element.text.strip() for element in self.find_all(locator)]

    def select_by_value(self, locator: Locator, value: str) -> None:
        """Обирає значення у випадаючому списку <select>."""
        Select(self.find(locator)).select_by_value(value)

    def is_visible(self, locator: Locator, timeout: int = 3) -> bool:
        """Перевіряє, чи відображається елемент протягом timeout секунд."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_until_invisible(self, locator: Locator) -> bool:
        """Очікує, доки елемент зникне зі сторінки."""
        return self.wait.until(
            EC.invisibility_of_element_located(locator),
            message=f"Елемент {locator} не зник за {self.timeout} с",
        )

    def wait_for_url_contains(self, fragment: str) -> bool:
        """Очікує, доки URL міститиме вказаний фрагмент."""
        return self.wait.until(
            EC.url_contains(fragment),
            message=f"URL не містить '{fragment}' за {self.timeout} с",
        )

    @property
    def current_url(self) -> str:
        """Поточна адреса сторінки."""
        return self.driver.current_url
