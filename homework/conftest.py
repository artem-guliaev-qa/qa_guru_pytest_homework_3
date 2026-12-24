import pytest
from selenium import webdriver


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.get('https://qa-guru.github.io/one-page-form/text-box.html')
    driver.maximize_window()
    yield driver
    driver.quit()
