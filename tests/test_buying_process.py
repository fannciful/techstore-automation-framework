"""Наскрізний (E2E) тест повного циклу покупки."""
import allure

from pages.login_page import LoginPage
from utils.config import Messages, Products, Users
from utils.data_generator import generate_customer


@allure.epic("TechStore")
@allure.feature("Оформлення замовлення")
@allure.story("Повний цикл покупки")
class TestBuyingProcess:

    @allure.title("Успішна покупка товару від логіну до підтвердження")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.tag("e2e", "smoke")
    def test_buying_process(self, login_page: LoginPage):
        customer = generate_customer()

        inventory = login_page.login(Users.STANDARD, Users.PASSWORD)
        with allure.step("Перевірити, що вхід виконано успішно"):
            assert inventory.is_opened(), "Каталог товарів не відкрився"

        inventory.add_to_cart(Products.BACKPACK)
        with allure.step("Перевірити, що лічильник кошика дорівнює 1"):
            assert inventory.get_cart_count() == 1

        cart = inventory.go_to_cart()
        with allure.step(f"Перевірити, що «{Products.BACKPACK}» є в кошику"):
            assert cart.has_item(Products.BACKPACK), (
                f"Товару «{Products.BACKPACK}» немає в кошику"
            )

        checkout = cart.click_checkout()
        checkout.fill_shipping_info(
            customer.first_name, customer.last_name, customer.postal_code
        ).click_continue()
        with allure.step("Перевірити сторінку огляду замовлення"):
            assert checkout.is_overview_opened()
            assert Products.BACKPACK in checkout.get_overview_item_names()

        checkout.click_finish()
        with allure.step("Перевірити фінальне повідомлення"):
            assert checkout.get_complete_message() == Messages.ORDER_COMPLETE
