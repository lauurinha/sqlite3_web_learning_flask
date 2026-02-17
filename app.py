from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__, template_folder='.')

def init_db():
    with sqlite3.connect('users.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        ''')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/signup', methods=['POST'])
def signup_user():
    data = request.json
    name = data.get('name')
    email = data.get('email')

    try:
        with sqlite3.connect('users.db') as conn:
            cursor = conn.cursor()

            cursor.execute('INSERT INTO users (name, email) VALUES (?, ?)', (name, email))
            conn.commit()
            return jsonify({"message": "User signed up with success!"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"message": "Error: Email has already been signed up!"}), 400

@app.route('/users', methods=['GET'])
def list_users():
    with sqlite3.connect('users.db') as conn:
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()

        users_list = [{"id": u[0], "name": u[1], "email": u[2]} for u in users]
        return jsonify(users_list)
    
if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)