import time
import allure

# Разработать максимально простой проект, с “реализацией логики” на уровне print,
# который использовал бы все рассмотренные нами возможности библиотеки pytest и allure.
@allure.epic("Главная страница интернет-магазина")
@allure.feature("Проверка функциональности корзины")
class TestShopCart:
    @allure.story("Успешное добавление товара в корзину")
    @allure.title("Добавление первого товара в корзину")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.testcase("https://example.com/test-case-1", "ссылка на тест-кейс 1")
    def test_add_first_product(self):
        with allure.step("Первый товар успешно добавлен!"):
            time.sleep(1)
        assert True

    @allure.story("Успешное добавление товара в корзину")
    @allure.title("Добавление второго товара в корзину")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.testcase("https://example.com/test-case-2", "ссылка на тест-кейс 2")
    def test_add_second_product(self):
        with allure.step("Второй товар успешно добавлен!"):
            time.sleep(1)
        assert True

    @allure.story("Удаление товара из корзины")
    @allure.title("Удаление последнего добавленного товара из корзины")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.testcase("https://example.com/test-case-3", "ссылка на тест-кейс 3")
    def test_delete_second_product(self):
        with allure.step("Последний добавленный товар успешно удалён!"):
            time.sleep(1)
            assert True

    @allure.story("Удаление товара из корзины")
    @allure.title("Удаление единственного товара из корзины")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.testcase("https://example.com/test-case-4", "ссылка на тест-кейс 4")
    def test_delete_first_product(self):
        with allure.step("Единственный товар успешно удален!"):
            time.sleep(1)
        assert True

    @allure.story("Удаление товара из корзины")
    @allure.title("Попытка удаления товара из пустой карзины")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.testcase("https://example.com/test-case-5", "ссылка на тест-кейс 5")
    @allure.issue("https://example.com/bug-1", "ссылка на баг-репорт")
    def test_delete_unknown_product(self):
        with allure.step("Неудачное удаление товара!"):
            time.sleep(1)
        assert False
