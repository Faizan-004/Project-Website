#pylint: disable=duplicate-code
#this was causing serious issues when it shouldn't
import sqlite3
from flask import Flask, request, jsonify


app = Flask(__name__)

# Function to get the database connection
def get_db_connection():
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/bookmarks/', methods=['POST'])
def add_bookmark():
    "Add a bookmark for a user and a pet"
    user_id = request.json.get('user_id')
    pet_id = request.json.get('pet_id')

    if not pet_id or not user_id:
        return jsonify({'error': 'user_id and pet_id are required'}), 400

    try:
        # Insert bookmark into the database
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO bookmarks (user_id, pet_id) VALUES (?, ?)', (user_id, pet_id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Bookmark added', 'user_id': user_id, 'pet_id': pet_id}), 201

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database insertion failed'}), 500

@app.route('/bookmarks/<int:user_id>', methods=['GET'])
def get_user_bookmarks(user_id):
    "Get all bookmarks for a specific user"
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM bookmarks WHERE user_id = ?', (user_id,))
        bookmarks = cursor.fetchall()
        conn.close()

        if not bookmarks:
            return jsonify({'error': 'No bookmarks found for user'}), 404

        # Convert results to a list of dictionaries
        bookmarks_list = [dict(bookmark) for bookmark in bookmarks]
        return jsonify(bookmarks_list), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500

@app.route('/bookmarks/', methods=['DELETE'])
def delete_bookmark():
    "Delete a bookmark for a user and a pet"
    user_id = request.json.get('user_id')
    pet_id = request.json.get('pet_id')

    if not user_id or not pet_id:
        return jsonify({'error': 'user_id and pet_id are required'}), 400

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

if __name__ == "__main__":
    app.run(debug=True)
