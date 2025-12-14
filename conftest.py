import os

import pytest
import tempfile

from dotenv import load_dotenv
from selenium import webdriver

import http_client
from helpers import user_helpers

load_dotenv()


@pytest.fixture
def api_client():
    # фикстура для создания HttpClient
    host = os.getenv("HOST")
    api_client = http_client.HttpClient(host)
    return api_client


@pytest.fixture
def user():
    # фикстура для создания модели пользователя

    # setup
    return user_helpers.User.random()


@pytest.fixture
def not_authorized_user(api_client):
    # фикстура для создания пользователя в системе

    # создали и вышли
    user = user_helpers.User.random()
    response = api_client.auth_register(user.email, user.password, user.name)
    refresh_token = response.json()["refreshToken"]
    api_client.auth_logout(refresh_token)

    # setup
    yield user

    # вошли и удалили
    response = api_client.auth_login(user.email, user.password)
    access_token = response.json()["accessToken"]
    api_client.delete_user(access_token)


@pytest.fixture(params=['firefox', 'chrome'])
def driver(request):
    # фикстура для инициализации веб-драйвера с поддержкой Chrome и Firefox
    host = os.getenv("HOST")
    browser_name = request.param
    driver = None

    try:
        if browser_name == 'firefox':
            options = webdriver.FirefoxOptions()
            options.add_argument('--width=1920')
            options.add_argument('--height=1080')
            driver = webdriver.Firefox(options=options)
        elif browser_name == 'chrome':
            options = webdriver.ChromeOptions()
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--window-size=1920,1080")
            temp_dir = tempfile.mkdtemp()
            options.add_argument(f"--user-data-dir={temp_dir}")
            driver = webdriver.Chrome(options=options)

        driver.implicitly_wait(5)
        driver.get(host)
        yield driver

    finally:
        if driver:
            driver.quit()
