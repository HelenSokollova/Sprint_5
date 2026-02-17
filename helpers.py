import random
import string

class TestRegistration:
    @staticmethod
    def generate_valid_email():
        username_length = random.randint(5, 10)
        username = ''.join(random.choices(string.ascii_lowercase, k=username_length))
        return f"{username}@yandex.ru"
    
class TestCreateAd:
    @staticmethod
    def generate_test_name():
        random_number = random.randint(1000, 10000)
        return f"тест{random_number}"