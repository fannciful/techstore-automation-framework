FROM python:3.12-slim

# Системний Chromium + ChromeDriver однієї версії та Java для Allure CLI
RUN apt-get update && apt-get install -y --no-install-recommends \
        chromium \
        chromium-driver \
        default-jre-headless \
        wget \
        unzip \
    && rm -rf /var/lib/apt/lists/*

# Allure CLI для генерації HTML-звіту всередині контейнера
ARG ALLURE_VERSION=2.32.0
RUN wget -q "https://github.com/allure-framework/allure2/releases/download/${ALLURE_VERSION}/allure-${ALLURE_VERSION}.zip" \
    && unzip -q "allure-${ALLURE_VERSION}.zip" -d /opt \
    && ln -s "/opt/allure-${ALLURE_VERSION}/bin/allure" /usr/local/bin/allure \
    && rm "allure-${ALLURE_VERSION}.zip"

ENV CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER_PATH=/usr/bin/chromedriver \
    HEADLESS=true \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Запуск тестів і генерація HTML-звіту в reports/allure-report
CMD ["sh", "-c", "pytest; status=$?; allure generate reports/allure-results -o reports/allure-report --clean; exit $status"]
