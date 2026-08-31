import requests
import allure
import copy
from data import URL, ResponseMessage, ValidIngredientsData, InvalidIngredientsData


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Успешное создание заказа')
    def test_create_order_success(self, authorized_user):

        payload = copy.deepcopy(ValidIngredientsData.PAYLOAD)

        with allure.step('Отправляем запрос на создание заказа для авторизованного пользователя'):  
            response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_ORDER}', json=payload, headers={'Authorization': authorized_user["accessToken"]})

        with allure.step('Проверяем код ответа 200'):
            assert response.status_code == 200

        with allure.step('Проверяем, что получено значение по ключу "success" и оно является True'):
            assert response.json()["success"] and response.json()["success"] == True

        with allure.step('Проверяем, что получено значение по ключу "name" и оно типа str'):
            assert response.json()["name"] and isinstance(response.json()["name"], str)

        with allure.step('Проверяем, что получено значение по ключу "order" и оно типа dict'):
            assert response.json()["order"] and isinstance(response.json()["order"], dict)

        with allure.step('Проверяем, что получено значение по ключу "number" и оно типа int'):
            assert response.json()["order"]["number"] and isinstance(response.json()["order"]["number"], int)


    # из ответа преподавателя по данному запросу - ожидаем статус 200
    @allure.title('Заказ невозможно создать: неавторизованный пользователь')
    def test_create_order_without_authorization_failed(self):

        payload = copy.deepcopy(ValidIngredientsData.PAYLOAD)

        with allure.step('Отправляем запрос на создание заказа для неавторизованного пользователя'):  
            response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_ORDER}', json=payload)

        with allure.step('Проверяем код ответа 200'):
            assert response.status_code == 200    


    @allure.title('Заказ невозможно создать: пустой список ингредиентов') 
    def test_create_order_without_ingredients_failed(self, authorized_user):

        with allure.step('Отправляем запрос на создание заказа с пустым списком ингредиентов'):
            response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_ORDER}', json={"ingredients": []}, headers={'Authorization': authorized_user["accessToken"]})

        with allure.step('Проверяем код ответа 400'):
            assert response.status_code == 400

        with allure.step('Проверяем, что значение по ключу "success" - False'):
            assert response.json()["success"] == False

        with allure.step(f'Проверяем наличие сообщения и текст ошибки в ответе: {ResponseMessage.MISSING_INGREDIENTS}'):
            assert response.json()["message"] and response.json()["message"] == ResponseMessage.MISSING_INGREDIENTS


    @allure.title('Заказ невозможно создать: невалидный хэш ингредиента')
    def test_create_order_inavlid_ingredient_hash_failed(self, authorized_user):

        payload = copy.deepcopy(InvalidIngredientsData.PAYLOAD)

        with allure.step('Отправляем запрос на создание заказа c ингредиентом с невалидным хэшем'):
            response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_ORDER}', json=payload, headers={'Authorization': authorized_user["accessToken"]})

        with allure.step('Проверяем код ответа 500'):
            assert response.status_code == 500