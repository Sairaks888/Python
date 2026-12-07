from flask import Flask, render_template, request

app = Flask(__name__)

# Структура баз данных для каждого задания
DB_STRUCTURES = {
    'task1': {
        'title': '№1: Моря, реки и притоки',
        'description': 'Река может впадать в море или быть притоком другой реки. Используем ссылку на саму себя (self-reference) и ссылку на море.',
        'tables': [
            {'name': 'seas', 'fields': ['id (PK)', 'name']},
            {'name': 'rivers', 'fields': ['id (PK)', 'name', 'sea_id (FK -> seas.id)', 'inflow_river_id (FK -> rivers.id)']}
        ]
    },
    'task2': {
        'title': '№2: Пользователи и сообщения',
        'description': 'Пользователи обмениваются сообщениями. В сообщении есть отправитель и получатель.',
        'tables': [
            {'name': 'users', 'fields': ['id (PK)', 'name']},
            {'name': 'messages', 'fields': ['id (PK)', 'sender_id (FK -> users.id)', 'receiver_id (FK -> users.id)', 'text', 'created_at']}
        ]
    },
    'task3': {
        'title': '№3: Футбольные игры',
        'description': 'Игра содержит дату, две команды. Игроки принадлежат командам.',
        'tables': [
            {'name': 'teams', 'fields': ['id (PK)', 'name']},
            {'name': 'players', 'fields': ['id (PK)', 'name', 'team_id (FK -> teams.id)']},
            {'name': 'games', 'fields': ['id (PK)', 'date', 'team1_id (FK -> teams.id)', 'team2_id (FK -> teams.id)']}
        ]
    },
    'task4': {
        'title': '№4: Форум (категории, темы, посты, ЛС)',
        'description': 'Иерархия: Категория -> Тема -> Пост. Плюс личные сообщения.',
        'tables': [
            {'name': 'users', 'fields': ['id (PK)', 'name']},
            {'name': 'categories', 'fields': ['id (PK)', 'name']},
            {'name': 'topics', 'fields': ['id (PK)', 'name', 'category_id (FK -> categories.id)', 'author_id (FK -> users.id)']},
            {'name': 'posts', 'fields': ['id (PK)', 'text', 'topic_id (FK -> topics.id)', 'author_id (FK -> users.id)']},
            {'name': 'messages', 'fields': ['id (PK)', 'sender_id (FK -> users.id)', 'receiver_id (FK -> users.id)', 'text']}
        ]
    },
    'task5': {
        'title': '№5: Социальная сеть',
        'description': 'Пользователи, друзья (многие ко многим), стена, комментарии, ЛС.',
        'tables': [
            {'name': 'users', 'fields': ['id (PK)', 'name']},
            {'name': 'friends', 'fields': ['user1_id (FK -> users.id)', 'user2_id (FK -> users.id)']},
            {'name': 'wall_posts', 'fields': ['id (PK)', 'text', 'author_id (FK -> users.id)', 'owner_id (FK -> users.id)']},
            {'name': 'comments', 'fields': ['id (PK)', 'text', 'post_id (FK -> wall_posts.id)', 'author_id (FK -> users.id)']},
            {'name': 'messages', 'fields': ['id (PK)', 'sender_id (FK -> users.id)', 'receiver_id (FK -> users.id)', 'text']}
        ]
    },
    'task6': {
        'title': '№6: Генеалогическое дерево',
        'description': 'Гибкая структура для поиска родственников в любом колене (Self-Reference).',
        'tables': [
            {'name': 'people', 'fields': ['id (PK)', 'name', 'father_id (FK -> people.id)', 'mother_id (FK -> people.id)']},
            {'name': 'relations', 'fields': ['id (PK)', 'person1_id (FK -> people.id)', 'person2_id (FK -> people.id)', 'relation_type (брат, сестра и т.д.)']}
        ]
    }
}

@app.route('/')
def index():
    task_key = request.args.get('task', 'task1')
    task_data = DB_STRUCTURES.get(task_key, DB_STRUCTURES['task1'])
    
    return render_template(
        'index.html', 
        tasks=DB_STRUCTURES,
        selected_task=task_key,
        data=task_data
    )

if __name__ == '__main__':
    app.run(debug=True)