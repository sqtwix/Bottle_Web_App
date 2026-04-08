from bottle import post, request
import re
from datetime import date
import pdb
import json
import os

JSON_FILE = 'questions.json'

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

    pdb.set_trace()

    # Проверка валидности вопроса
    valid, msg = is_question_valid(question)
    if not valid:
        return f"Error: {msg}"

    # Загрузка существующих данных
    data = load_questions()

    if mail in data:
        # data[mail] = [имя, [список вопросов]]
        existing_name, questions_list = data[mail]
        if existing_name != name:
            data[mail][0] = name
        # Добавляем вопрос, если его ещё нет
        if question.lower() not in questions_list:
            questions_list.append(question.lower())
        else:
            return "Вы уже задали этот вопрос!"
    else:
        # Новая запись: [имя, [вопрос]]
        data[mail] = [name, [question]]

    # Сохраняем обновлённые данные
    save_questions(data)

    # Загрузка существующих данных
    data = load_questions()


    questions[mail] = [name, question]
    
    # pdb.set_trace()

    return f"Thanks {name}! The answer will be sent to the mail {mail}. Access date: {today}" 

# ДОП ФУНКЦИИ

def load_questions():
    """Загружает данные из JSON-файла. Если файла нет, возвращает пустой словарь."""
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_questions(data):
    """Сохраняет данные в JSON-файл."""
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def is_question_valid(question):
    """Проверяет вопрос: длина > 3 и не состоит только из цифр."""
    if len(question) <= 3:
        return False, "Вопрос должен содержать более 3 символов."
    if question.isdigit():
        return False, "Вопрос не может состоять только из цифр."
    return True, ""

# Дополнительная функция для проверки валидности домена
def is_valid_domain(email):
    domain_zone = email.split('.')[-1].lower()
        
    allowed_domains = ['ru', 'com', 'net', 'org', 'edu', 'gov', 'mil', 'info', 
                          'biz', 'site', 'tech', 'io', 'uk', 'de', 'fr', 'jp', 'cn']
        
    return domain_zone in allowed_domains