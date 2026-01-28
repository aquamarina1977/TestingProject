import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os


@pytest.fixture(scope="function")
def driver():
    """Фикстура для инициализации Chrome драйвера"""
    options = Options()
    options.add_argument("--window-size=1920,1080")

    # Используем chromedriver.exe из текущей директории
    current_dir = os.path.abspath(os.path.dirname(__file__))

    link = "http://suninjuly.github.io/file_input.html"
    driver = webdriver.Chrome()
    driver.get(link)

    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def login_page(driver):
    """Фикстура для страницы логина"""
    from pages.login_page import LoginPage
    page = LoginPage(driver)
    page.open()
    return page
