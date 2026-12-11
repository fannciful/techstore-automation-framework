"""Допоміжні методи для генерації тестових даних."""
import random
import string
import uuid
from dataclasses import dataclass

from faker import Faker

_faker = Faker()


@dataclass(frozen=True)
class Customer:
    """Дані покупця для форми доставки."""

    first_name: str
    last_name: str
    postal_code: str
    email: str


def random_email(domain: str = "techstore.test") -> str:
    """Повертає унікальну випадкову електронну адресу."""
    return f"qa_{uuid.uuid4().hex[:10]}@{domain}"


def random_string(length: int = 8) -> str:
    """Повертає випадковий рядок з латинських літер."""
    return "".join(random.choices(string.ascii_letters, k=length))


def random_password(length: int = 12) -> str:
    """Повертає випадковий пароль (гарантовано невалідний для сайту)."""
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choices(alphabet, k=length))


def random_postal_code() -> str:
    """Повертає випадковий п'ятизначний поштовий індекс."""
    return f"{random.randint(10000, 99999)}"


def generate_customer() -> Customer:
    """Генерує повний набір даних покупця."""
    return Customer(
        first_name=_faker.first_name(),
        last_name=_faker.last_name(),
        postal_code=random_postal_code(),
        email=random_email(),
    )
