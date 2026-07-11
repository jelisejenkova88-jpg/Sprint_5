from selenium.webdriver.common.by import By


class RegistrationLocators: 
    NAME_FIELD = (By.XPATH,".//div[label[text()='Имя']]/input") # Поле 'Имя'
    EMAIL_FIELD = (By.XPATH,".//div[label[text()='Email']]/input") # Поле 'Email'
    PASSWORD_FIELD = (By.XPATH, ".//input[@type='password']") # Поле 'Пароль'
    REGISTRATION_BUTTON = (By.XPATH, ".//button[contains(text(), 'Зарегистрироваться')] ") # Кнопка 'Зарегистрироваться'
    ERROR_MESSAGE = (By.XPATH, ".//p[@class='input__error text_type_main-default']") # Сообщение 'Некорректный пароль'
    
class LoginLocators:
    EMAIL_FIELD = (By.XPATH,".//div[label[text()='Email']]/input") # Поле 'Email'
    PASSWORD_FIELD = (By.XPATH, ".//input[@type='password']") # Поле 'Пароль'
    LOGIN_BUTTON = (By.XPATH, ".//button[contains(text(), 'Войти')] ") # Кнопка 'Войти'
    REGISTRATION_PAGE_LOGIN = (By.LINK_TEXT, 'Войти') # Кнопка 'Войти' в форме регистрации
    PASSWORD_RECOVERY_BUTTON = (By.LINK_TEXT, 'Восстановить пароль') # Кнопка 'Восстановить пароль'

class OrderPageLocators:
    ORDER_BUTTON = (By.XPATH, ".//div/button[text()='Оформить заказ']") #Кнопка 'Оформить заказ'

class MainPageLocators:
    LOGIN_BUTTON = (By.XPATH, ".//div/button[text()='Войти в аккаунт']") # Кнопка 'Войти в аккаунт'
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']") # Кнопка 'Личный Кабинет'
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']") # Кнопка 'Конструктор'
    LOGO_STELLAR_BURGERS = (By.XPATH, './/div[contains(@class, "AppHeader_header__logo")]/a[@href="/"]') # Лого на главной страницы
    BURGER_TITLE = (By.XPATH, ".//h1[text()='Соберите бургер']") #Заголовок страницы

class ForgotPasswordLocators:
    EMAIL_FIELD = (By.CSS_SELECTOR, ".input__textfield[type='text']") # Поле 'Email'
    RESTORE_BUTTON = (By.XPATH, ".//button[text()='Восстановить']") # Кнопка 'Восстановить'
    LOGIN_BUTTON = (By.LINK_TEXT, 'Войти') # Кнопка 'Войти' на странице восстановления пароля

class LogoutLocators:
    LOGOUT_BUTTON =(By.XPATH, ".//button[text()='Выход']") # Кнопка 'Выход' в личном кабинете

class ConstructorLocators:
    BUN_TAB = (By.XPATH, ".//span[text()='Булки']") # Раздел 'Булки' в конструкторе
    SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']") # Раздел 'Соусы' в конструкторе
    FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']") # Раздел 'Начинки' в конструкторе 
    CURRENT_TAB = (By.XPATH, ".//div[contains(@class,'tab_tab_type_current')]") # Активный таб
