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

    name_pattern = r'^[a-zA-Z]'

    if not is_valid_by_regular(mail):
        return "Error: невалидная почта. Образец валидной username@example.com"
    
    if not is_valid_domain(mail):
        return "Error. Невалидный домен. Он должне быть из списка: ru, com, net, org, edu, gov, mil, info, biz, site, tech, io, uk, de, fr, jp, cn"

   # pdb.set_trace()

    # Проверка валидности вопроса
    valid, msg = is_question_valid(question)
    if not valid:
        return f"Error: {msg}"

    # Загрузка существующих данных
    data = load_questions()

    if mail in data:
        existing_name, questions_list = data[mail]
        if is_duplicate(question, questions_list):
            return "Вы уже задавали этот вопрос (с учётом формулировки без знака вопроса)!"
        if existing_name != name:
            data[mail][0] = name
        questions_list.append(question)
    else:
        data[mail] = [name, [question]]

    save_questions(data)

    today = date.today()
    return f"Thanks {name}! The answer will be sent to the mail {mail}. Access date: {today}"

def is_valid_by_regular(email):
    """
    Вынесененная проверка почты на соотвесткие регулярному выражению
    """
    email_pattern = r'^[a-zA-Z0-9][a-zA-Z0-9._%+-]{0,62}@[a-zA-Z0-9][a-zA-Z0-9-]{1,62}\.[a-zA-Z]{2,}$'
    return bool(re.match(email_pattern, email))

# ДОП ФУНКЦИИ

def normalize_question(question):
    """Приводит вопрос к каноническому виду для сравнения:
    - удаляет завершающий знак вопроса (один или несколько) и пробелы
    - приводит к нижнему регистру
    """
    if not question:
        return ""
    q = question.strip()
    # Удаляем один или несколько вопросительных знаков в конце
    q = re.sub(r'\?+$', '', q)
    q = q.strip()
    return q.lower()

def is_duplicate(question, questions_list):
    """Проверяет, есть ли вопрос в списке."""
    norm_q = normalize_question(question)
    for existing in questions_list:
        if normalize_question(existing) == norm_q:
            return True
    return False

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