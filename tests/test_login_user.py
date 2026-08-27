import pytest
import requests
import allure
from data import URL, ResponseMessage


@allure.feature('Авторизация пользователя')
class TestLoginUser:

    @allure.title('Успешная авторизация пользователя')
    def test_login_user_success(self, registered_user):

        with allure.step('Отправляем запрос на авторизацию пользователя'):
            response = requests.post(f'{URL.MAIN_URL}{URL.LOGIN_USER}', json=registered_user["data"])

        with allure.step('Проверяем код ответа 200'):
            assert response.status_code == 200

        with allure.step('Проверяем, что получено значение по ключу "success" и оно является "True"'):
            assert response.json()["success"] and response.json()["success"] == True

        with allure.step('Проверяем, что получено значение по ключу "user" и оно содержит в себе почту и имя пользователя'):
            assert response.json()["user"] and response.json()["user"] == {"email":registered_user["data"]["email"], "name": registered_user["name"]}

        with allure.step('Проверяем, что "Bearer" есть в значении по ключу "accessToken", а само значение по ключу типа str'):
            assert "Bearer" in response.json()["accessToken"] and isinstance(response.json()["accessToken"], str)

        with allure.step('Проверяем, что ключ "refreshToken" есть в ответе и его значение типа str'):
            assert "refreshToken" in response.json() and isinstance(response.json()["refreshToken"], str)

        registered_user["accessToken"] = response.json()["accessToken"]


    @allure.title('Авторизация пользователя не пройдена: невалидные логин или пароль')
    @pytest.mark.parametrize('invalid_field', ["email", "password"])
    def test_login_user_invalid_field(self, registered_user, invalid_field):

        registered_user["data"][invalid_field] = f'{registered_user["data"][invalid_field]}123'

        with allure.step(f'Отправляем запрос на авторизацию пользователя с невалидным полем: {invalid_field}'):
            response = requests.post(f'{URL.MAIN_URL}{URL.LOGIN_USER}', json=registered_user["data"])

        with allure.step('Проверяем код ответа 401'):
            assert response.status_code == 401

        with allure.step('Проверяем, что значение по ключу "success" - False'):
            assert response.json()["success"] == False

        with allure.step(f'Проверяем наличие сообщения и текст ошибки в ответе: {ResponseMessage.INVALID_FIELDS}'):
            assert response.json()["message"] and response.json()["message"] == ResponseMessage.INVALID_FIELDS
 