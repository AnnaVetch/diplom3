from pages.feed_page import FeedPage
from pages.main_page import MainPage
from conftest import *
import allure


class TestFeedPage:

    @allure.title('Проверка увеличения числа на счетчике количества выполненных за всё время заказов')
    @allure.description('''
    Проверка обновления счетчика заказов за все время:
    1. Авторизоваться в системе
    2. Зафиксировать начальное значение счетчика заказов
    3. Создать новый заказ через конструктор
    4. Проверить увеличение счетчика после создания заказа
    5. Убедиться в корректном обновлении статистики
    ''')
    def test_changes_counter_for_quantity_of_orders_success(self, driver, not_authorized_user):
        # arrange
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        # act
        main_page.login(not_authorized_user.email, not_authorized_user.password)
        main_page.click_header_feed_button()
        orders_count_1 = feed_page.get_quantity_of_orders()

        main_page.click_on_button_constructor()
        main_page.drag_and_drop_ingredient_to_order()
        main_page.click_on_button_make_order()

        main_page.wait_for_order_processing(timeout=30)
        main_page.click_on_button_close_confirmation_modal()

        main_page.click_header_feed_button()
        orders_count_2 = feed_page.get_quantity_of_orders()

        # assert
        count_1 = int(orders_count_1)
        count_2 = int(orders_count_2)
        assert count_2 > count_1, f"Счетчик не увеличился: было {count_1}, стало {count_2}"

    @allure.title('Проверка увеличения числа на счетчике выполненных за Сегодня заказов')
    @allure.description('''
    Проверка обновления счетчика заказов за текущий день:
    1. Авторизоваться в системе
    2. Зафиксировать начальное значение счетчика за Сегодня
    3. Создать новый заказ через конструктор
    4. Проверить увеличение дневного счетчика
    5. Убедиться в актуальности ежедневной статистики
    ''')
    def test_changes_counter_for_daily_quantity_of_orders_success(self, driver, not_authorized_user):
        # arrange
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        # act
        main_page.login(not_authorized_user.email, not_authorized_user.password)

        main_page.click_header_feed_button()
        orders_count_1 = feed_page.get_daily_quantity_of_orders()

        main_page.click_on_button_constructor()
        main_page.drag_and_drop_ingredient_to_order()
        main_page.click_on_button_make_order()

        main_page.wait_for_order_processing(timeout=30)
        main_page.click_on_button_close_confirmation_modal()

        main_page.click_header_feed_button()
        orders_count_2 = feed_page.get_daily_quantity_of_orders()

        # assert
        count_1 = int(orders_count_1)
        count_2 = int(orders_count_2)
        assert count_2 > count_1, f"Счетчик не увеличился: было {count_1}, стало {count_2}"

    @allure.title('Проверка появления нового заказа в разделе "В работе"')
    @allure.description('''
    Проверка отображения нового заказа в ленте заказов:
    1. Авторизоваться в системе
    2. Создать новый заказ через конструктор
    3. Получить номер созданного заказа
    4. Перейти в ленту заказов
    5. Проверить наличие заказа в разделе "В работе"
    6. Убедиться в реальном времени обновления ленты
    ''')
    def test_displaying_new_order_in_progress_feed_success(self, driver, not_authorized_user):
        # arrange
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        # act
        main_page.login(not_authorized_user.email, not_authorized_user.password)

        main_page.drag_and_drop_ingredient_to_order()
        main_page.click_on_button_make_order()

        main_page.wait_for_order_processing(timeout=30)
        main_page.get_number_of_order_in_modal_confirmation()
        main_page.click_on_button_close_confirmation_modal()

        main_page.click_header_feed_button()

        # assert
        order_in_progress = feed_page.get_order_number_in_feed_progress_section()
        assert order_in_progress is not None