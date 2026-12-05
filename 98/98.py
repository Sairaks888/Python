from flask import Flask, render_template, request, redirect, url_for, abort
from storage import JsonStorage   

app = Flask(__name__)
storage = JsonStorage()          


@app.route('/')
def index():
    users = storage.all()
    return render_template('index.html', users=users)


@app.route('/add', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        age = int(request.form.get('age') or 0)

        if not name or not email:
            return "Имя и email обязательны", 400

        storage.add(name, email, age)
        return redirect(url_for('index'))

    return render_template('add_user.html')


@app.route('/edit/<int:user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    user = storage.get(user_id)
    if not user:
        abort(404)

    if request.method == 'POST':
        storage.update(
            user_id,
            request.form['name'],
            request.form['email'],
            int(request.form.get('age') or 0),
        )
        return redirect(url_for('index'))

    return render_template('add_user.html', user=user)


@app.route('/delete/<int:user_id>')
def delete_user(user_id):
    storage.delete(user_id)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)