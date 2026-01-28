from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Локаторы
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    INVENTORY_CONTAINER = (By.ID, "inventory_container")

    def open(self):
        """Открыть страницу логина"""
        self.driver.get("https://www.saucedemo.com/")
        return self

    def enter_username(self, username):
        """Ввести имя пользователя"""
        element = self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        element.clear()
        element.send_keys(username)
        return self

    def enter_password(self, password):
        """Ввести пароль"""
        element = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        element.clear()
        element.send_keys(password)
        return self

    def click_login(self):
        """Нажать кнопку логина"""
        element = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        element.click()
        return self

    def login(self, username, password):
        """Выполнить полный процесс логина"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def get_error_message(self):
        """Получить текст ошибки"""
        try:
            error_element = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return error_element.text
        except TimeoutException:
            return None

    def is_inventory_page_displayed(self):
        """Проверить, отображается ли страница инвентаря"""
        try:
            self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
            return True
        except TimeoutException:
            return False

    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url

    def is_error_message_displayed(self):
        """Проверить, отображается ли сообщение об ошибке"""
        try:
            self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return True
        except TimeoutException:
            return False