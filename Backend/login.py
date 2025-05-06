import sqlite3
from flask import jsonify, request, session


def get_db_connection():
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn

def logins():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id, password FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()

        if user is None:
            return jsonify({'error': 'Invalid username or password'}), 401

        # Compare plain text passwords (not secure)
        if password == user['password']:
            # Store the user ID in the session for persistence
            session['user_id'] = user['id']
            session['username'] = username  # Store username if needed

            if username == 'admin':
                return jsonify({'message': 'Admin login successful'}), 200
            return jsonify({'message': 'Login successful'}), 200

        return jsonify({'error': 'Invalid username or password'}), 401
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
    finally:
        conn.close()
