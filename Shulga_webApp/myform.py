from bottle import post, request
import re
from datetime import date
import pdb

@post('/home', method='post')
def my_form():
    # Получение значений с формы
    question = request.forms.get("QUEST")
    mail = request.forms.get('ADRESS')
    name = request.forms.get('NAME')

    # словарь для хранения: ключ - почта, значение - пароль
    questions = {}

    # Проверка заполненгсти
    if not name:
        return "Error. Поле имени не заполнено"

    if not mail:
        return "Error. Поле почты не заполнено"

    if not question:
        return "Error. Поле вопроса не заполнено"

    # Получение текущий даты
    today = date.today()

    # Строгое регулярное выражение для проверки email
    # Разбор паттерна:
    # ^ - начало строки
    # [a-zA-Z0-9] - первый символ должен быть буквой или цифрой (не может начинаться с точки или спецсимволов)
    # [a-zA-Z0-9._%+-]{0,62} - последующие символы: буквы, цифры, точки, подчеркивания, проценты, плюсы, дефисы (до 62 символов)
    # @ - символ собачки (обязателен)
    # [a-zA-Z0-9] - первый символ домена - буква или цифра
    # [a-zA-Z0-9.-]{0,62} - последующие символы домена (буквы, цифры, точки, дефисы)
    # \. - точка перед доменной зоной
    # [a-zA-Z]{2,} - доменная зона: только буквы, минимум 2 символа
    # $ - конец строки

    # Регулярное выржание для почты
    email_pattern = r'^[a-zA-Z0-9][a-zA-Z0-9._%+-]{0,62}@[a-zA-Z0-9][a-zA-Z0-9-]{1,62}\.[a-zA-Z]{2,}$'
    name_pattern = r'^[a-zA-Z]'

    if not re.match(email_pattern, mail):
        return "Error: невалидная почта. Образец валидной username@example.com"
    
    if not is_valid_domain(mail):
        return "Error. Невалидный домен. Он должне быть из списка: ru, com, net, org, edu, gov, mil, info, biz, site, tech, io, uk, de, fr, jp, cn"

    questions[mail] = [name, question]
    
    pdb.set_trace()

    return f"Thanks {name}! The answer will be sent to the mail {mail}. Access date: {today}" 

# Дополнительная функция для проверки валидности домена
def is_valid_domain(email):
    domain_zone = email.split('.')[-1].lower()
        
    allowed_domains = ['ru', 'com', 'net', 'org', 'edu', 'gov', 'mil', 'info', 
                          'biz', 'site', 'tech', 'io', 'uk', 'de', 'fr', 'jp', 'cn']
        
    return domain_zone in allowed_domains