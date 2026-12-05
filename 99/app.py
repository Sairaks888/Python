from flask import Flask, render_template, redirect, url_for, flash
import db

app = Flask(__name__)
app.secret_key = 'dev-key'

db.create_db()


@app.route('/')
def index():
    users = db.get_users()
    return render_template('index.html', users=users)


@app.route('/dump')
def dump():
    d = db.make_dump()
    flash(f'Дамп создан: {len(d["rows"])} записей сохранено в dump_test.json')
    return redirect(url_for('index'))


@app.route('/restore')
def restore():
    try:
        db.restore_from_dump()
        flash('Таблица users восстановлена из дампа ✅')
    except FileNotFoundError as e:
        flash(str(e))
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)