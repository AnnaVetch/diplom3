from pages.account_page import AccountPage
from pages.main_page import MainPage
from conftest import *
import allure


class TestAccountPage:

    @allure.title('Проверка перехода в личный кабинет')
    @allure.description('''
    Проверка доступа к личному кабинету после авторизации:
    1. Выполнить вход в систему с валидными учетными данными
    2. Кликнуть на кнопку "Личный кабинет" в хедере сайта
    3. Проверить успешный переход в личный кабинет
    4. Убедиться в отображении кнопки "Выйти" - индикатор авторизации
    ''')
    def test_navigate_to_personal_account_success(self, driver, not_authorized_user):
        # arrange
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        # act
        main_page.login(not_authorized_user.email, not_authorized_user.password)
        main_page.click_on_personal_account_in_header()

        # assert
        assert account_page.check_logout_button_displayed()

    @allure.title('Проверка выполнения логаута по кнопке "Выйти"')
    @allure.description('''
    Проверка выхода из учетной записи через личный кабинет:
    1. Выполнить вход в систему
    2. Перейти в личный кабинет
    3. Кликнуть на кнопку "Выйти" для выхода из аккаунта
    4. Проверить успешный выход - появление кнопки "Зарегистрироваться"
    5. Убедиться в перенаправлении на страницу авторизации
    ''')
    def test_logout_from_profile_page_success(self, driver, not_authorized_user):
        # arrange
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        # act
        main_page.login(not_authorized_user.email, not_authorized_user.password)
        main_page.click_on_personal_account_in_header()
        account_page.click_on_logout_button()

        # assert
        account_page.wait_visibility_of_button_register()
        assert account_page.check_displaying_of_button_register()
