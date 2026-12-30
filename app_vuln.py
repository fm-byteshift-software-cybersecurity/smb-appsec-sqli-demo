import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, role TEXT)')
    conn.execute("INSERT OR IGNORE INTO users (username, role) VALUES ('admin', 'administrator')")
    conn.execute("INSERT OR IGNORE INTO users (username, role) VALUES ('fmbyteshiftsec', 'user')")
    conn.commit()
    conn.close()

@app.route('/search', methods=['GET'])
def search_user():
    username = request.args.get('username', '')
    
    # VULNERABILITY: Direct SQL query string concatenation
    query = f"SELECT * FROM users WHERE username = '{username}'"
    
    conn = get_db_connection()
    try:
        results = conn.execute(query).fetchall()
        conn.close()
        return jsonify([dict(ix) for ix in results])
    except Exception as e:
        conn.close()
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    init_db()
    app.run(host='127.0.0.1', port=5000, debug=False)