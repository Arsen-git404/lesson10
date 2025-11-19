"""Общие фикстуры для тестов."""

import os
import sys

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# чтобы можно было делать from pages import ...
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

@pytest.fixture
def driver():
    """Создаёт экземпляр Chrome WebDriver и закрывает его после теста.

    :return: веб-драйвер.
    :rtype: selenium.webdriver.remote.webdriver.WebDriver
    """
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    drv = webdriver.Chrome(service=service, options=options)
    yield drv
    drv.quit()
