import pytest
import requests
from data import URL
from helpers.generators import generate_user_data


@pytest.fixture
def registered_user():

    user_data = generate_user_data()

    response = requests.post(f'{URL.MAIN_URL}{URL.CREATE_USER}', json=user_data)

    registered_user_data = {"data": {"email":user_data["email"], "password":user_data["password"]}, "name": user_data["name"], "accessToken": response.json()["accessToken"]}

    yield registered_user_data

    if registered_user_data["accessToken"]:

        response = requests.delete(f'{URL.MAIN_URL}{URL.DELETE_USER}', headers={'Authorization': registered_user_data["accessToken"]})

        if response.status_code not in (200, 202, 204, 404):
            raise AssertionError(f'Не удалось удалить пользователя, код ошибки: {response.status_code}')


@pytest.fixture
def authorized_user(registered_user):

    response = requests.post(f'{URL.MAIN_URL}{URL.LOGIN_USER}', json=registered_user["data"])

    registered_user["accessToken"] = response.json()["accessToken"]

    return registered_user


@pytest.fixture
def user_cleanup():

    access_token = []

    yield access_token

    if access_token:
        response = requests.delete(f'{URL.MAIN_URL}{URL.DELETE_USER}', headers={'Authorization': access_token[0]})

        if response.status_code not in (200, 202, 204, 404):
            raise AssertionError(f'Не удалось удалить пользователя, код ошибки: {response.status_code}')
