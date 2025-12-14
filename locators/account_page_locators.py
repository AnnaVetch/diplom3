from selenium.webdriver.common.by import By


class AccountPageLocators:
    # форма авторизации
    AUTH_FORM = (By.XPATH, ".//div[@class = 'Auth_login__3hAey']")

    # поля ввода
    INPUT_EMAIL = (By.XPATH, ".//input[@name = 'name']")
    INPUT_PASSWORD = (By.XPATH, ".//input[@name = 'Пароль']")

    # кнопки авторизации
    BUTTON_LOGIN = (By.XPATH, "//button[text() = 'Войти']")
    BUTTON_REGISTER = (By.XPATH, "//a[text() = 'Зарегистрироваться']")
    BUTTON_RECOVER = (By.XPATH, "//a[text() = 'Восстановить пароль']")

    # заголовок страницы входа
    LOGIN_TITLE = (By.XPATH, "//h2[text()='Вход']")

    # локаторы личного кабинета
    BUTTON_LOGOUT = (By.XPATH, "//button[contains(text(), 'Выход')]")
