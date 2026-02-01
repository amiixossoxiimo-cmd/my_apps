import sqlite3
from flask import Flask, jsonify

app = Flask(__name__)

# Helper to connect to the internal SQLite database
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create the table if it doesn't exist
def init_db():
    conn = get_db()
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)')
    conn.commit()
    conn.close()

# Run initialization immediately
init_db()

@app.route('/')
def hello():
    return "App is ready! Try /add/John or /users"

@app.route('/add/<name>')
def add_user(name):
    conn = get_db()
    # Datadog will record this INSERT query
    conn.execute('INSERT INTO users (name) VALUES (?)', (name,))
    conn.commit()
    conn.close()
    return f"User {name} added!"

@app.route('/users')
def get_users():
    conn = get_db()
    # Datadog will record this SELECT query
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    
    user_list = [user['name'] for user in users]
    return jsonify(user_list)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
EOF
