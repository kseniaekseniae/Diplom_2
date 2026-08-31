class URL:

    MAIN_URL = 'https://stellarburgers.education-services.ru'
    CREATE_USER = '/api/auth/register'
    LOGIN_USER = '/api/auth/login'
    DELETE_USER = '/api/auth/user'
    CREATE_ORDER = '/api/orders'


class ResponseMessage:

    USER_EXIST = 'User already exists'
    MISSING_FIELDS = 'Email, password and name are required fields'
    INVALID_FIELDS = 'email or password are incorrect'
    MISSING_INGREDIENTS = 'Ingredient ids must be provided'    


class ValidIngredientsData:
    PAYLOAD = {
    "ingredients": [
    "61c0c5a71d1f82001bdaaa76",
    "61c0c5a71d1f82001bdaaa78",
    "61c0c5a71d1f82001bdaaa6d"]}


class InvalidIngredientsData:
    PAYLOAD = {
    "ingredients": [
    "61c0c5a71d1f82001bdaaa769",
    "61c0c5a71d1f82001bdaaa781",
    "61c0c5a71d1f82001bdaaa6d4"]}