import unittest
from myform import is_valid_by_regular

class TestEmailValidation(unittest.TestCase):
    def test_valid_emails(self):
        valid_emails = [
            "user@example.com",
            "m1@gmail.com",
            "first.last@domain.org",
            "123@test.ru",
            "user_name@mail.io",
            "ass@csb.cd",
            "user+filter@example.net",
            "user-name@example.co",
            "x@example.company",
            "simple@domain.name",
            "test_123@site.ru",
            "admin@mail.com"
        ]
        for email in valid_emails:
            with self.subTest(email=email):
                self.assertTrue(is_valid_by_regular(email), f"Email {email} должен считаться корректным")

    def test_invalid_emails(self):
        invalid_emails = [
            "",                       # пустая строка
            "1",                      # слишком коротко
            "m1@",                    # нет домена
            "@mail",                  # нет локальной части
            "user@.com",              # точка в начале домена
            "user@domain..com",       # две точки подряд
            "user@domain.c",          # домен верхнего уровня слишком короткий
            "user name@domain.com",   # пробел в локальной части
            "user@domain,com",        # запятая вместо точки
            "user@domain.cоm",        # кириллическая 'о' в домене
            "user@-domain.com",       # домен начинается с дефиса
            "user@domaiы-.com",       # домен заканчивается дефисом
            "user@domain.com.",       # точка в конце
            ".user@domain.com",       # локальная часть начинается с точки
            "user@domain..com",       # две точки в домене
            "a" * 65 + "@example.com", # локальная часть длиннее 63 символов
            "user@a" * 30 + ".com",   # слишком длинное имя домена
        ]
        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(is_valid_by_regular(email), f"Email {email} должен считаться некорректным")

if __name__ == "__main__":
    unittest.main()