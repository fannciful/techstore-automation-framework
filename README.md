# TechStore — фреймворк автоматизованого тестування

Фреймворк для UI-тестування інтернет-магазину [Swag Labs](https://www.saucedemo.com/),
побудований на патерні **Page Object**.

**Стек:** Python 3.10+, Selenium WebDriver 4, Pytest, Allure, Faker, Docker або Jenkins.

## Структура проєкту

```text
final_project/
├── pages/                     # Page Objects
│   ├── base_page.py           # BasePage: обгортки Selenium + WebDriverWait
│   ├── login_page.py          # LoginPage
│   ├── inventory_page.py      # InventoryPage: кошик, сортування
│   ├── cart_page.py           # CartPage
│   └── checkout_page.py       # CheckoutPage: форма доставки, завершення
├── tests/                     # Тестові сценарії (без локаторів)
│   ├── test_buying_process.py # E2E: від логіну до «Thank you for your order!»
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_cart.py
├── utils/
│   ├── config.py              # URL, таймаути, користувачі, очікувані тексти
│   └── data_generator.py      # Генерація тестових даних (email, ім'я, індекс)
├── reports/                   # Звіти Allure (у .gitignore)
├── conftest.py                # Фікстури: запуск і закриття драйвера, скриншот при падінні
├── pytest.ini                 # Конфігурація запуску
├── requirements.txt           # Залежності
├── Dockerfile                 # Запуск в ізольованому середовищі
├── Jenkinsfile                # CI-конвеєр для Jenkins
└── .github/workflows/tests.yml# CI для GitHub Actions
```

## Набір тестів (10)

| Файл | Тест | Що перевіряє |
|---|---|---|
| test_buying_process.py | test_buying_process | Повний цикл покупки «Sauce Labs Backpack» |
| test_login.py | test_successful_login | Успішний вхід |
| test_login.py | test_locked_out_user | Заблокований користувач |
| test_login.py | test_wrong_password | Неправильний пароль |
| test_login.py | test_empty_username | Порожній логін |
| test_inventory.py | test_add_multiple_items_to_cart | Лічильник кошика для 3 товарів |
| test_inventory.py | test_sort_by_price_low_to_high | Сортування за ціною |
| test_inventory.py | test_sort_by_name_z_to_a | Сортування за назвою Z→A |
| test_cart.py | test_remove_item_from_cart | Видалення товару з кошика |
| test_cart.py | test_checkout_with_empty_form | Валідація форми доставки |

## 1. Встановлення залежностей

Потрібні Python 3.10+ і Google Chrome. ChromeDriver завантажується автоматично
через Selenium Manager.

```bash
git clone <посилання-на-репозиторій>
cd final_project

python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

Для перегляду звіту потрібен **Allure CLI**, а для нього — Java 8+:

```bash
# Windows (Scoop)
scoop install allure
# macOS
brew install allure
# будь-яка ОС, через Node.js
npm install -g allure-commandline
```

## 2. Запуск тестів

```bash
pytest                       # усі тести, з вікном браузера
pytest --headless            # без вікна браузера
pytest --browser firefox     # у Firefox
pytest tests/test_buying_process.py   # лише E2E-сценарій
```

Результати Allure автоматично записуються в `reports/allure-results`
(налаштовано в `pytest.ini`).

Перевірка стилю коду (PEP8):

```bash
flake8 .
```

## 3. Перегляд звіту Allure

```bash
# Згенерувати та одразу відкрити звіт у браузері
allure serve reports/allure-results

# або згенерувати статичний HTML-звіт і відкрити його
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

## 4. Запуск у Docker

```bash
docker build -t techstore-autotests .
docker run --rm --shm-size=2g -v "$(pwd)/reports:/app/reports" techstore-autotests
```

Контейнер запускає тести в headless-режимі та генерує HTML-звіт у
`reports/allure-report`. Відкрийте його командою:

```bash
allure open reports/allure-report
```

На Windows (PowerShell) замість `$(pwd)` вкажіть `${PWD}`.

## 5. Запуск у Jenkins

1. Встановіть плагіни **Docker Pipeline** і **Allure Jenkins Plugin**. У розділі
   *Global Tool Configuration* додайте Allure Commandline.
2. Створіть задачу типу *Pipeline* → *Pipeline script from SCM* і вкажіть цей репозиторій.
3. Jenkins використає `Jenkinsfile`: збере Docker-образ, запустить тести та опублікує звіт Allure.

## Архітектурні рішення

- **BasePage** містить методи `open_url`, `find`, `click`, `get_text` та додаткові
  обгортки. Кожен із них чекає на елемент через `WebDriverWait`, тому фіксовані паузи не потрібні.
- **Локатори** зберігаються як атрибути класів сторінок. Тести викликають лише методи Page Object.
- **Методи сторінок повертають наступну сторінку**, наприклад `login()` → `InventoryPage`.
  Завдяки цьому тест читається як сценарій користувача.
- **Кроки Allure** (`@allure.step`) описують дії мовою користувача, наприклад
  «Користувач натискає кнопку «Увійти»». Коли тест падає, до звіту автоматично
  додаються скриншот і URL.
- **Конфігурацію** можна змінити без правок коду через змінні оточення:
  `BASE_URL`, `DEFAULT_TIMEOUT`, `BROWSER`, `HEADLESS`, `CHROME_BIN`, `CHROMEDRIVER_PATH`.
