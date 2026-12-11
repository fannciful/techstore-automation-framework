"""Централізована конфігурація фреймворку.

Значення можна перевизначити змінними оточення, що зручно для CI/CD.
"""
import os

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "10"))


class Users:
    """Тестові облікові записи Swag Labs."""

    STANDARD = "standard_user"
    LOCKED_OUT = "locked_out_user"
    PASSWORD = "secret_sauce"


class Products:
    """Назви товарів, що використовуються в тестах."""

    BACKPACK = "Sauce Labs Backpack"
    BIKE_LIGHT = "Sauce Labs Bike Light"
    BOLT_T_SHIRT = "Sauce Labs Bolt T-Shirt"


class Messages:
    """Очікувані тексти повідомлень застосунку."""

    ORDER_COMPLETE = "Thank you for your order!"
    LOCKED_OUT = "Epic sadface: Sorry, this user has been locked out."
    WRONG_CREDENTIALS = (
        "Epic sadface: Username and password do not match "
        "any user in this service"
    )
    USERNAME_REQUIRED = "Epic sadface: Username is required"
    FIRST_NAME_REQUIRED = "Error: First Name is required"
