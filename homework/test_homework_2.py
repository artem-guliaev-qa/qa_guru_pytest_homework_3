import allure
import pytest

from selenium.webdriver.common.by import By


# Добавить в свои проекты Selenium максимально полную поддержку возможностей pytest и
# allure.
@allure.epic("Страница c данными")
@allure.feature("Ввод данных")
class TestTextBox:
    @pytest.mark.parametrize(
        "permanent_address",
        ["г. Самара, ул. Печерская, д. 55", "г. Москва, ул. Иванова, д. 2"],
        ids=[
            "P_ADDRESS:г. Самара, ул. Печерская, д. 55",
            "P_ADDRESS:г. Москва, ул. Иванова, д. 2",
        ],
    )
    @pytest.mark.parametrize(
        "current_address",
        ["г. Москва, ул. Иванова, д. 2", "г. Самара, ул. Печерская, д. 55"], ids=[
            "C_ADDRESS:г. Москва, ул. Иванова, д. 2",
            "C_ADDRESS:г. Самара, ул. Печерская, д. 55",
        ],
    )
    @pytest.mark.parametrize(
        "user_email", ["test_1111@mail.com", "test_222@mail.com"],

        ids=[
            "EMAIL:test_1111@mail.com",
            "EMAIL:test_222@mail.com",
        ],
    )
    @pytest.mark.parametrize(
        "user_name", ["Oleg", "Petr"], ids=[
            "NAME:Oleg",
            "NAME:Petr",
        ], )
    @allure.story("Ввод валидных данных в форму")
    @allure.title("Вариации ввода валидных данных в форму")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_text_box(
        self,
        browser, user_name, user_email, current_address,
        permanent_address,
    ):
        browser.find_element(By.ID, 'userName').send_keys(user_name)
        browser.find_element(By.ID, 'userEmail').send_keys(user_email)
        browser.find_element(By.ID, 'currentAddress').send_keys(current_address)
        browser.find_element(By.ID, 'permanentAddress').send_keys(permanent_address)

        browser.find_element(By.ID, 'submit').click()

        result_box = browser.find_element(By.ID, 'output')
        assert user_name in result_box.text
        assert user_email in result_box.text
        assert current_address in result_box.text
        assert permanent_address in result_box.text

    @allure.story("Ввод невалидной эл. почты")
    @allure.title("Попытка указать цифры вместо валидной эл. почты")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.issue("https://example.com/bug-123")
    def test_invalid_email(self, browser):
        with allure.step("Ввод невалидной эл. почты"):
            browser.find_element(By.ID, 'userEmail').send_keys("123")
        with allure.step("Нажатие на кнопку Submit"):
            browser.find_element(By.ID, 'submit').click()
        with allure.step("Проверка отправленных данных в output"):
            allure.attach(
                browser.get_screenshot_as_png(),
                name="скриншот страницы",
                attachment_type=allure.attachment_type.PNG,
            )
            result_box = browser.find_element(By.ID, 'output')
            assert "123" in result_box.text
