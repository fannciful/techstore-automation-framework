"""Тести кошика та валідації форми оформлення."""
import allure

from pages.inventory_page import InventoryPage
from utils.config import Messages, Products


@allure.epic("TechStore")
@allure.feature("Кошик")
class TestCart:

    @allure.story("Видалення товару")
    @allure.title("Видалення товару з кошика")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_remove_item_from_cart(self, inventory_page: InventoryPage):
        inventory_page.add_to_cart(Products.BACKPACK)
        cart = inventory_page.go_to_cart()
        with allure.step("Перевірити, що товар є в кошику"):
            assert cart.has_item(Products.BACKPACK)

        cart.remove_item(Products.BACKPACK)
        with allure.step("Перевірити, що кошик порожній"):
            assert cart.get_item_names() == []

    @allure.story("Валідація форми доставки")
    @allure.title("Оформлення з порожньою формою показує помилку")
    @allure.severity(allure.severity_level.NORMAL)
    def test_checkout_with_empty_form(self, inventory_page: InventoryPage):
        inventory_page.add_to_cart(Products.BACKPACK)
        checkout = inventory_page.go_to_cart().click_checkout()
        checkout.click_continue()
        with allure.step("Перевірити повідомлення «First Name is required»"):
            assert checkout.get_error_message() == Messages.FIRST_NAME_REQUIRED
