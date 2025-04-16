"notifications.py"
from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/notifications/', methods=['POST'])
def notification():
    n_type = request.args.get('n_type')
    user_id = request.args.get('user_id')
    pet_id = request.args.get('pet_id')
    accept_refuse = request.args.get('accept_refuse')

    if not n_type or not user_id or not accept_refuse or not user_id:
        return jsonify({'error': 'n_type, user_id, and accept_refuse are required'}), 400

    message = ''

    # Optional: fetch pet name if pet_id is provided
    pet_name = ''
    if pet_id:
        try:
            conn = get_db_connection()
            pet = conn.execute("SELECT name FROM pets WHERE id = ?", (pet_id,)).fetchone()
            pet_name = pet['name'] if pet else ''
            conn.close()
        except Exception as e:
            print(f"Error fetching pet: {e}")
            return jsonify({'error': 'Internal server error'}), 500

    if n_type == 'adoption' and accept_refuse == 'accept':
        message = f'You have officially adopted {pet_name or "a pet"}!'
    elif n_type == 'adoption' and accept_refuse == 'refuse':
        message = 'This pet is currently unavailable for adoption.'
    elif n_type == 'questionnaire' and accept_refuse == 'accept':
        message = 'Your questionnaire has been successfully submitted.'
    elif n_type == 'questionnaire' and accept_refuse == 'refuse':
        message = 'An issue has been encountered when submitting your questionnaire.'
    elif n_type == 'questionnaire_approval' and accept_refuse == 'accept':
        message = 'Congratulations! You have been approved as an adopter.'
    elif n_type == 'questionnaire_approval' and accept_refuse == 'refuse':
        message = 'We cannot approve you as an adopter at this time.'
    else:
        return jsonify({'error': 'Invalid notification type or status'}), 400

    # Insert notification
    try:
        conn = get_db_connection()
        conn.execute(
            '''
            INSERT INTO notifications (user_id, n_type, accept_refuse, message)
            VALUES (?, ?, ?, ?)
            ''',
            (user_id, n_type, accept_refuse, message)
        )
        conn.commit()
        conn.close()
        return jsonify({
            'message': 'Notification created successfully',
            'user_id': user_id,
            'type': n_type,
            'status': accept_refuse,
            'notification_message': message
        }), 201
    except Exception as e:
        print(f"Error inserting notification: {e}")
        return jsonify({'error': 'Database insertion failed'}), 500

@app.route('/notifications/<int:user_id>', methods=['GET'])
def get_notification(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM notifications WHERE user_id = ?", (user_id,))
        notifs = cursor.fetchall()
        notifs_list = [dict(row) for row in notifs]
        if not notifs_list:
            return jsonify({'error': 'No notifications found'}), 404
        return jsonify(notifs_list), 200
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
    finally:
        conn.close()

if __name__ == "__main__":
    app.run(debug=True)
