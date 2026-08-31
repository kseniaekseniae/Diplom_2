import pytest
import requests
import allure
from data import URL, ResponseMessage
from helpers.generators import generate_user_data


@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Успешное создание пользователя')
    def test_create_user_success(self):

        user_data = generate_user_data()

        with allure.step('Отправляем запрос на создание пользователя'):
         response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_USER}', json=user_data) 

        with allure.step('Проверяем код ответа 200'):
            assert response.status_code == 200

        with allure.step('Проверяем, что получено значение по ключу "success" и оно является "True"'):
            assert response.json()["success"] and response.json()["success"] == True

        with allure.step('Проверяем, что получено значение по ключу "user" и оно содержит в себе почту и имя пользователя'):
            assert response.json()["user"] and response.json()["user"] == {"email":user_data["email"], "name": user_data["name"]}

        with allure.step('Проверяем, что "Bearer" есть в значении по ключу "accessToken", а само значение по ключу типа str'):
            assert "Bearer" in response.json()["accessToken"] and isinstance(response.json()["accessToken"], str)

        with allure.step('Проверяем, что ключ "refreshToken" есть в ответе и его значение типа str'):
            assert "refreshToken" in response.json() and isinstance(response.json()["refreshToken"], str)


    @allure.title('Пользователя невозможно создать дважды: использование данных ранее созданного пользователя')
    def test_create_user_twice_failed(self, user_data):

        with allure.step('Отправляем запрос на создание пользователя'):
            response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_USER}', json=user_data)

        with allure.step('Проверяем код ответа 200'):
            assert response.status_code == 200

        with allure.step('Отправляем повторный запрос на создание пользователя с теми же данными'):
            response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_USER}', json=user_data)

        with allure.step('Проверяем код ответа 403'):
            assert response.status_code == 403

        with allure.step('Проверяем, что значение по ключу "success" - False'):
            assert response.json()["success"] == False

        with allure.step(f'Проверяем наличие сообщения и текст ошибки в ответе: {ResponseMessage.USER_EXIST}'):
            assert response.json()["message"] and response.json()["message"] == ResponseMessage.USER_EXIST

        with allure.step('Проверяем, что в ответе нет ключа "accessToken"'):
            assert "accessToken" not in response.json()

        with allure.step('Проверяем, что в ответе нет ключа "refreshToken"'):
            assert "refreshToken" not in response.json()


    @allure.title(f'Пользователя невозможно создать: отсутствие поля почты, пароля или имени в json')
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_missing_reqired_field_failed(self, field):

        user_data = generate_user_data()

        del user_data[field]  

        with allure.step(f'Отправляем запрос на создание пользователя с отсутствующим полем: {field}'):
            response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_USER}', json=user_data)

        with allure.step('Проверяем код ответа 403'):
            assert response.status_code == 403

        with allure.step('Проверяем, что значение по ключу "success" - False'):
            assert response.json()["success"] == False

        with allure.step(f'Проверяем наличие сообщения и текст ошибки в ответе: {ResponseMessage.MISSING_FIELDS}'):
            assert response.json()["message"] and response.json()["message"] == ResponseMessage.MISSING_FIELDS

        with allure.step('Проверяем, что в ответе нет ключа "accessToken"'):
            assert "accessToken" not in response.json()

        with allure.step('Проверяем, что в ответе нет ключа "refreshToken"'):
            assert "refreshToken" not in response.json()