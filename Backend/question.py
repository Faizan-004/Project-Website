from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Function to get a database connection
def get_db_connection():
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/questionnaire/', methods=['POST'])
def submit_questionnaire():
    """
    Submit a questionnaire for a user and auto-approve based on conditions.
    If the user is under 18, does not have a government ID, or does not have an address,
    the approval will be set to 0. Otherwise, it will be set to None (Pending).
    """
    data = request.get_json()
    required_fields = ['user_id', 'age', 'ownedpetbefore', 'govid', 'address']

    # Validate input to ensure all required fields are provided
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'All fields except approval are required'}), 400

    user_id = data['user_id']
    age = data['age']
    ownedpetbefore = data['ownedpetbefore']
    govid = data['govid']
    address = data['address']

    # Auto set approval to 0 if underage, no govid, or no address
    auto_approval = 0 if (age < 18 or not govid or not address.strip()) else None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if the user has already submitted a questionnaire
        cursor.execute("SELECT * FROM questionnaire WHERE user_id = ?", (user_id,))
        if cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Questionnaire already submitted for this user'}), 409

        # Insert new questionnaire into the database
        cursor.execute('''
            INSERT INTO questionnaire (user_id, age, ownedpetbefore, govid, address, approval)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, age, ownedpetbefore, govid, address, auto_approval))
        conn.commit()
        conn.close()

        return jsonify({
            'message': 'Questionnaire submitted successfully',
            'approval': auto_approval if auto_approval is not None else 'Pending'
        }), 201

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error'}), 500

@app.route('/questionnaire/<int:user_id>', methods=['PUT'])
def update_approval(user_id):
    """
    Update the approval status of a questionnaire for a specific user.
    The approval value should be either 0 (rejected) or 1 (approved).
    """
    data = request.get_json()
    approval = data.get('approval')

    # Check if the approval value is valid (0 or 1)
    if approval not in [0, 1]:
        return jsonify({'error': 'Approval must be 0 (rejected) or 1 (approved)'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if the questionnaire exists for the given user_id
        cursor.execute('SELECT * FROM questionnaire WHERE user_id = ?', (user_id,))
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Questionnaire not found'}), 404

        # Update the approval status
        cmd = 'UPDATE questionnaire SET approval = ? WHERE user_id = ?'
        cursor.execute(cmd, (approval, user_id))
        conn.commit()
        conn.close()

        return jsonify({'message': 'Approval status updated successfully'}), 200

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error'}), 500

@app.route('/questionnaire/', methods=['GET'])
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

@app.route('/questionnaire/pending', methods=['GET'])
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

if __name__ == '__main__':
    app.run(debug=True)
