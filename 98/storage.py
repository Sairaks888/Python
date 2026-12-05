import json
import os

DATA_FILE = 'data.json'


# ========== ХРАНЕНИЕ В ПАМЯТИ ==========
class MemoryStorage:
    """Просто список в памяти процесса. Данные теряются при перезапуске."""
    def __init__(self):
        self.users = []
        self._next_id = 1

    def all(self):
        return self.users

    def get(self, user_id):
        return next((u for u in self.users if u['id'] == user_id), None)

    def add(self, name, email, age):
        user = {'id': self._next_id, 'name': name, 'email': email, 'age': age}
        self._next_id += 1
        self.users.append(user)
        return user

    def update(self, user_id, name, email, age):
        user = self.get(user_id)
        if user:
            user.update({'name': name, 'email': email, 'age': age})
        return user

    def delete(self, user_id):
        self.users = [u for u in self.users if u['id'] != user_id]


class JsonStorage:
    """Данные сохраняются в файл — не теряются при перезапуске."""
    def __init__(self, path=DATA_FILE):
        self.path = path
        if not os.path.exists(path):
            with open(path, 'w', encoding='utf-8') as f:
                json.dump({'users': [], 'next_id': 1}, f)

    def _load(self):
        with open(self.path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save(self, data):
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def all(self):
        return self._load()['users']

    def get(self, user_id):
        return next((u for u in self.all() if u['id'] == user_id), None)

    def add(self, name, email, age):
        data = self._load()
        user = {'id': data['next_id'], 'name': name, 'email': email, 'age': age}
        data['next_id'] += 1
        data['users'].append(user)
        self._save(data)
        return user

    def update(self, user_id, name, email, age):
        data = self._load()
        for u in data['users']:
            if u['id'] == user_id:
                u.update({'name': name, 'email': email, 'age': age})
                self._save(data)
                return u
        return None

    def delete(self, user_id):
        data = self._load()
        data['users'] = [u for u in data['users'] if u['id'] != user_id]
        self._save(data)