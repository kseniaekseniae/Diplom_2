from faker import Faker

def generate_user_data():

    fake = Faker()

    name = fake.name()
    email = fake.email(domain='ya.ru')
    password = fake.password(8)

    return {"email": email, "password": password, "name": name}