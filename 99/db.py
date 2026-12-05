import json
import os
import shutil
from datetime import datetime

DB_FILE = 'test.json'               
DUMP_FILE = 'dump_test.json'         

INITIAL_USERS = [
    {'id': 1, 'name': 'user1', 'age': 23, 'salary': 400},
    {'id': 2, 'name': 'user2', 'age': 25, 'salary': 500},
    {'id': 3, 'name': 'user3', 'age': 23, 'salary': 500},
    {'id': 4, 'name': 'user4', 'age': 30, 'salary': 900},
    {'id': 5, 'name': 'user5', 'age': 27, 'salary': 500},
    {'id': 6, 'name': 'user6', 'age': 28, 'salary': 900},
]


def create_db():
    """№1: Создаёт «базу данных test» с таблицей users."""
    if os.path.exists(DB_FILE):
        print(f'БД {DB_FILE} уже существует, пропускаем создание')
        return

    database = {
        'db_name': 'test',
        'created_at': datetime.now().isoformat(timespec='seconds'),
        'tables': {
            'users': INITIAL_USERS,  
        },
    }
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(database, f, ensure_ascii=False, indent=2)
    print(f' БД test создана, таблица users наполнена ({len(INITIAL_USERS)} записей)')


def load_db():
    """Читает «БД» из файла."""
    with open(DB_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_db(database):
    """Сохраняет «БД» обратно в файл."""
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(database, f, ensure_ascii=False, indent=2)


def get_users():
    """SELECT * FROM users"""
    return load_db()['tables']['users']


def make_dump():
    """№2: Делает дамп таблицы users в отдельный файл."""
    database = load_db()
    dump = {
        'dump_name': 'test_users_dump',
        'created_at': datetime.now().isoformat(timespec='seconds'),
        'db_name': database['db_name'],
        'table': 'users',
        'rows': database['tables']['users'],
    }
    with open(DUMP_FILE, 'w', encoding='utf-8') as f:
        json.dump(dump, f, ensure_ascii=False, indent=2)
    return dump

def restore_from_dump():
    """Восстанавливает таблицу users из дампа."""
    if not os.path.exists(DUMP_FILE):
        raise FileNotFoundError('Дамп не найден')

    with open(DUMP_FILE, 'r', encoding='utf-8') as f:
        dump = json.load(f)

    database = load_db()
    database['tables']['users'] = dump['rows']
    save_db(database)
    return dump

if __name__ == '__main__':
    create_db()