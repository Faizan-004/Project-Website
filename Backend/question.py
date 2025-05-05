"""question.py"""
# pylint: disable=line-too-long
# pylint: disable=too-many-return-statements
# pylint: disable=simplifiable-if-expression
import sqlite3
import os
import time
from flask import request, jsonify, session, current_app
from werkzeug.utils import secure_filename


UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    "allow file"
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_db_connection():
    "db conn"
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row
    return conn

def submit_questionnaire():
    """
    Submit a questionnaire for a user and auto-approve based on conditions.
    If the user is under 18, does not upload a government ID, or does not have an address,
    the approval will be set to 0. Otherwise, it will be set to None (Pending).
    """
    if 'user_id' not in session:
        return jsonify({'error': 'User is not logged in'}), 401

    user_id = session['user_id']

    # Multipart form data: use request.form and request.files
    pet_id_raw = request.form.get('pet_id')
    age_raw = request.form.get('age')
    ownedpetbefore = request.form.get('ownedpetbefore')
    govid_file = request.files.get('govid')
    address = request.form.get('address')

    # Validate pet_id
    try:
        pet_id = int(pet_id_raw)
    except (TypeError, ValueError):
        return jsonify({'error': 'Invalid pet ID'}), 400

    # Validate age
    try:
        age = int(age_raw)
    except (TypeError, ValueError):
        return jsonify({'error': 'Age must be a valid number'}), 400

    # Validate govid file
    if not govid_file or govid_file.filename == '':
        return jsonify({'error': 'Government ID file is required'}), 400

    if not allowed_file(govid_file.filename):
        return jsonify({'error': 'Unsupported file type for government ID'}), 400

    # Ensure upload folder exists
    os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Secure and uniquely name the file
    filename = f"{user_id}_{int(time.time())}_{secure_filename(govid_file.filename)}"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    govid_file.save(filepath)

    if not all([pet_id, age is not None, ownedpetbefore, filepath, address]):
        return jsonify({'error': 'All fields are required'}), 400

    ownedpetbefore_bool = True if ownedpetbefore == 'yes' else False
    auto_approval = 0 if (age < 18 or not filepath or not address.strip()) else None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Prevent duplicate submissions for same user-pet pair
        cursor.execute("SELECT * FROM questionnaire WHERE user_id = ? AND pet_id = ?", (user_id, pet_id))
        if cursor.fetchone():
            conn.close()
            return jsonify({'error': 'You have already submitted for this pet'}), 409

        cursor.execute('''
            INSERT INTO questionnaire (user_id, pet_id, age, ownedpetbefore, govid, address, approval)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, pet_id, age, ownedpetbefore_bool, filepath, address, auto_approval))

        conn.commit()
        conn.close()

        return jsonify({
            'message': 'Questionnaire submitted successfully',
            'approval': auto_approval if auto_approval is not None else 'Pending'
        }), 201

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error'}), 500


def update_approval(user_id):
    """
    Update the approval status of a questionnaire for a specific user.
    The approval value should be either 0 (rejected) or 1 (approved).
    """
    data = request.get_json()
    approval = data.get('approval')

    if approval not in [0, 1]:
        return jsonify({'error': 'Approval must be 0 (rejected) or 1 (approved)'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM questionnaire WHERE user_id = ?', (user_id,))
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Questionnaire not found'}), 404

        cursor.execute('UPDATE questionnaire SET approval = ? WHERE user_id = ?', (approval, user_id))
        conn.commit()
        conn.close()

        return jsonify({'message': 'Approval status updated successfully'}), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error'}), 500


def get_all_questionnaires():
    """
    Retrieve all questionnaire submissions from the database.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM questionnaire')
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            return jsonify({'error': 'No questionnaire records found'}), 404

        return jsonify([dict(row) for row in rows]), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500


def get_pending_questionnaires():
    """
    Retrieve all questionnaires that have no approval decision yet (approval is NULL).
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM questionnaire WHERE approval IS NULL')
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            return jsonify({'error': 'No pending questionnaires found'}), 404

        return jsonify([dict(row) for row in rows]), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
