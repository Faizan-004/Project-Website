#pylint: disable=duplicate-code
#this was causing serious issues when it shouldn't
import sqlite3
from flask import request, jsonify

def get_db_connection():
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row
    return conn

def create_adoption():
    "Create a new adoption request with approval left empty (NULL)"
    data = request.get_json()
    pet_id = data.get('pet_id')
    user_id = data.get('user_id')

    if not user_id or not pet_id:
        return jsonify({'error': 'user_id and pet_id are required'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if this adoption request already exists
        cursor.execute(
            'SELECT * FROM adoptions WHERE user_id = ? AND pet_id = ?', (user_id, pet_id)
        )
        if cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Adoption request already exists'}), 409

        # Insert request with NULL approval
        cursor.execute(
            'INSERT INTO adoptions (user_id, pet_id, approval) VALUES (?, ?, ?)',
            (user_id, pet_id, None)
        )
        conn.commit()
        conn.close()

        return jsonify({
            'message': 'Adoption request created successfully',
            'user_id': user_id,
            'pet_id': pet_id,
            'approval': None
        }), 201

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error'}), 500

def update_approval_adoption():
    "Update the approval status of an adoption request"
    data = request.get_json()
    user_id = data.get('user_id')
    pet_id = data.get('pet_id')
    approval = data.get('approval')

    if not all([user_id, pet_id]) or approval not in [0, 1]:
        return jsonify({'error': 'user_id, pet_id, and valid approval (0 or 1) are required'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Ensure the record exists
        cursor.execute(
            'SELECT * FROM adoptions WHERE user_id = ? AND pet_id = ?', (user_id, pet_id)
        )
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Adoption request not found'}), 404

        # Update the approval value
        cursor.execute(
            'UPDATE adoptions SET approval = ? WHERE user_id = ? AND pet_id = ?',
            (approval, user_id, pet_id)
        )
        conn.commit()
        conn.close()

        return jsonify({'message': 'Approval status updated successfully'}), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error'}), 500

def get_user_adoptions(user_id):
    "Retrieve all adoption requests submitted by a specific user"
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM adoptions WHERE user_id = ?', (user_id,))
        results = cursor.fetchall()
        conn.close()

        if not results:
            return jsonify({'error': 'No adoptions found for this user'}), 404

        return jsonify([dict(row) for row in results]), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

def get_all_adoptions():
    "Retrieve all adoption requests"
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM adoptions')
        results = cursor.fetchall()
        conn.close()

        if not results:
            return jsonify({'error': 'No adoption requests found'}), 404

        return jsonify([dict(row) for row in results]), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Internal server error'}), 500
