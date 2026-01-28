import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


@allure.epic("Тестирование авторизации")
@allure.feature("Функциональность логина")
class TestLogin:

    @allure.story("Успешный логин")
    @allure.title("Успешный вход с валидными данными")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_login(self, login_page):
        """Тест успешного входа с валидными учетными данными"""
        with allure.step("Ввести валидные учетные данные"):
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Проверить, что произошел переход на страницу инвентаря"):
            assert login_page.is_inventory_page_displayed(), "Страница инвентаря не отображается"

        with allure.step("Проверить URL страницы инвентаря"):
            current_url = login_page.get_current_url()
            assert "inventory" in current_url, f"Некорректный URL после логина: {current_url}"

    @allure.story("Неуспешный логин")
    @allure.title("Логин с неверным паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_with_wrong_password(self, login_page):
        """Тест входа с неверным паролем"""
        with allure.step("Ввести валидный логин и неверный пароль"):
            login_page.login("standard_user", "wrong_password")

        with allure.step("Проверить сообщение об ошибке"):
            error_message = login_page.get_error_message()
            assert login_page.is_error_message_displayed(), "Сообщение об ошибке не отображается"
            assert "Epic sadface: Username and password do not match any user in this service" in error_message

    @allure.story("Логин заблокированного пользователя")
    @allure.title("Попытка входа заблокированным пользователем")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_out_user_login(self, login_page):
        """Тест входа заблокированным пользователем"""
        with allure.step("Ввести учетные данные заблокированного пользователя"):
            login_page.login("locked_out_user", "secret_sauce")

        with allure.step("Проверить сообщение об ошибке блокировки"):
            error_message = login_page.get_error_message()
            assert login_page.is_error_message_displayed(), "Сообщение об ошибке не отображается"
            assert "Epic sadface: Sorry, this user has been locked out" in error_message

    @allure.story("Логин с пустыми полями")
    @allure.title("Попытка входа с пустыми полями")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_empty_fields(self, login_page):
        """Тест входа с пустыми полями"""
        with allure.step("Нажать кнопку логина без ввода данных"):
            login_page.click_login()

        with allure.step("Проверить сообщение об ошибке для пустых полей"):
            error_message = login_page.get_error_message()
            assert login_page.is_error_message_displayed(), "Сообщение об ошибке не отображается"
            assert "Epic sadface: Username is required" in error_message

    @allure.story("Логин пользователем с проблемами производительности")
    @allure.title("Логин пользователем performance_glitch_user")
    @allure.severity(allure.severity_level.NORMAL)
    def test_performance_glitch_user_login(self, login_page):
        """Тест входа пользователем с проблемами производительности"""
        with allure.step("Ввести учетные данные performance_glitch_user"):
            login_page.login("performance_glitch_user", "secret_sauce")

        with allure.step("Проверить, что страница инвентаря загрузилась"):
            # Увеличиваем время ожидания для пользователя с проблемами производительности
            login_page.wait = WebDriverWait(login_page.driver, 30)
            assert login_page.is_inventory_page_displayed(), "Страница инвентаря не отображается после задержки"

        with allure.step("Проверить URL страницы инвентаря"):
            current_url = login_page.get_current_url()
            assert "inventory" in current_url, f"Некорректный URL после логина: {current_url}"