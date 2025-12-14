from selenium.webdriver.common.by import By


class MainPageLocators:
    # кнопка "Конструктор" в шапке сайта
    BUTTON_CONSTRUCTOR = (By.XPATH, '//p[text() = "Конструктор"]')

    # кнопка "Лента заказов"
    BUTTON_ORDER_FEED_IN_HEADER = (By.XPATH, "//p[text()='Лента Заказов']")

    # кнопка "Личный кабинет"
    BUTTON_PERSONAL_ACCOUNT = (By.XPATH, "//p[text()='Личный Кабинет']")

    # заголовок конструктора
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")

    # окно "Детали ингредиента"
    MODAL_OF_INGREDIENT = (By.XPATH, "//section[contains(@class, 'Modal_modal')]")

    # кнопка с крестиком, закрывающая окно "Детали ингредиента"
    BUTTON_CLOSE_MODAL = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")

    # оверлей модального окна
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")

    # картинка ингредиента в общем списке
    BURGER_INGREDIENT = (By.XPATH, './/img[@alt="Флюоресцентная булка R2-D3"]')

    # место,куда перетаскиваются инредиенты
    BASKET_FOR_INGREDIENTS = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket__')]")

    # количество экземпляров ингредиента в заказе (счетчик)
    COUNT_OF_INGREDIENTS = (By.XPATH,
                            ".//ul[contains(@class, 'BurgerIngredients_ingredients__')]//p[contains(text(),'Флюоресцентная булка R2-D3')]/following-sibling::div//p[contains(@class, 'counter')]")

    # кнопка "Оформить заказ"
    BUTTON_MAKE_ORDER = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")

    # кнопка "Войти в аккаунт"
    BUTTON_LOGIN_TO_ORDER = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")

    # номер заказа в модальном окне
    ORDER_MODAL = (By.XPATH, ".//div[contains(@class, 'Modal_modal__container')]")

    # временный номер заказа(заглушка)
    ORDER_NUMBER_LOADING = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")

    # финальный номер заказа
    ORDER_NUMBER_CONFIRM = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")

    # кнопка с крестиком, закрывающая окно подтвержденного заказа
    BUTTON_CLOSE_CONFIRMATION = (By.XPATH,
                                 "//div[contains(@class, 'Modal_modal__')]//button[contains(@class, 'Modal_modal__close')]")
