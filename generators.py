from faker import Faker
import random
import string

faker = Faker()

def generate_registration_data(cohort_number: int, domain: str = "yandex.ru"):
    first_name = faker.first_name()
    last_name = faker.last_name()

    random_digits = ''.join(random.choices(string.digits, k=3))
    email = f"{first_name.lower()}_{last_name.lower()}{cohort_number}_{random_digits}@{domain}"

    password = faker.password(length=10, special_chars=True, digits=True, upper_case=True)

    return first_name, email, password
