# pylint: disable=too-many-lines
# pylint: disable=line-too-long
import sqlite3
from flask import request, jsonify, session

# Function to get the database connection
def get_db_connection():
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row
    return conn

def add_bookmark():
    "Add a bookmark for the currently logged-in user"
    if 'user_id' not in session:
        return jsonify({'error': 'User not logged in'}), 401
    data = request.get_json()
    user_id = session['user_id']
    pet_id = data.get('pet_id')

    if not pet_id:
        return jsonify({'error': 'pet_id is required'}), 400

    try:
        # Check if the pet is already bookmarked
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM bookmarks WHERE user_id = ? AND pet_id = ?', (user_id, pet_id))
        existing_bookmark = cursor.fetchone()

        if existing_bookmark:
            return jsonify({'error': 'Pet already bookmarked'}), 409  # Pet already bookmarked

        # Insert the new bookmark
        cursor.execute('INSERT INTO bookmarks (user_id, pet_id) VALUES (?, ?)', (user_id, pet_id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Bookmark added', 'user_id': user_id, 'pet_id': pet_id}), 201

    except sqlite3.IntegrityError:
        return jsonify({'error': 'Bookmark already exists'}), 409

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database insertion failed'}), 500

def get_user_bookmarks(user_id):
    "Get all bookmarks for a specific user"
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM bookmarks WHERE user_id = ?', (user_id,))
        bookmarks = cursor.fetchall()
        conn.close()

        # Return an empty list instead of an error if no bookmarks exist
        bookmarks_list = [dict(bookmark) for bookmark in bookmarks]
        return jsonify(bookmarks_list), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500


def delete_bookmark():
    "Delete a bookmark for a user and a pet"
    if 'user_id' not in session:
        return jsonify({'error': 'User not logged in'}), 401

    user_id = session['user_id']
    pet_id = request.json.get('pet_id')

    if not pet_id:
        return jsonify({'error': 'pet_id is required'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Delete the bookmark from the database
        cursor.execute('DELETE FROM bookmarks WHERE user_id = ? AND pet_id = ?', (user_id, pet_id))
        conn.commit()
        conn.close()

        if cursor.rowcount == 0:
            return jsonify({'error': 'Bookmark not found'}), 404

        return jsonify({'message': 'Bookmark deleted successfully'}), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database deletion failed'}), 500

# New route to check if a specific pet is bookmarked
def is_bookmarked():
    if 'user_id' not in session:
        return jsonify({'error': 'User not logged in'}), 401

    pet_id = request.args.get('pet_id')
    if not pet_id:
        # Instead of throwing an error, we can simply return False here,
        # as no pet is bookmarked yet.
        return jsonify({'isBookmarked': False}), 200

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT 1 FROM bookmarks WHERE user_id = ? AND pet_id = ?', (session['user_id'], pet_id))
        result = cursor.fetchone()
        conn.close()

        # If the pet is bookmarked, return isBookmarked as True, else False
        return jsonify({'isBookmarked': bool(result)}), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error'}), 500

