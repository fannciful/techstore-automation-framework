"""Тести каталогу товарів: кошик і сортування."""
import allure

from pages.inventory_page import InventoryPage
from utils.config import Products


@allure.epic("TechStore")
@allure.feature("Каталог товарів")
class TestInventory:

    @allure.story("Додавання до кошика")
    @allure.title("Лічильник кошика відображає кількість доданих товарів")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_multiple_items_to_cart(self, inventory_page: InventoryPage):
        inventory_page.add_to_cart(Products.BACKPACK)
        inventory_page.add_to_cart(Products.BIKE_LIGHT)
        inventory_page.add_to_cart(Products.BOLT_T_SHIRT)
        with allure.step("Перевірити, що лічильник кошика дорівнює 3"):
            assert inventory_page.get_cart_count() == 3

    @allure.story("Сортування")
    @allure.title("Сортування товарів за ціною: від дешевих до дорогих")
    @allure.severity(allure.severity_level.NORMAL)
    def test_sort_by_price_low_to_high(self, inventory_page: InventoryPage):
        inventory_page.sort_by(InventoryPage.SORT_PRICE_ASC)
        prices = inventory_page.get_product_prices()
        with allure.step("Перевірити, що ціни впорядковано за зростанням"):
            assert prices == sorted(prices), f"Порядок цін: {prices}"

    @allure.story("Сортування")
    @allure.title("Сортування товарів за назвою: від Z до A")
    @allure.severity(allure.severity_level.NORMAL)
    def test_sort_by_name_z_to_a(self, inventory_page: InventoryPage):
        inventory_page.sort_by(InventoryPage.SORT_NAME_DESC)
        names = inventory_page.get_product_names()
        with allure.step("Перевірити, що назви впорядковано від Z до A"):
            assert names == sorted(names, reverse=True), f"Порядок: {names}"
