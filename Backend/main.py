"""main.py"""
# pylint: disable=too-many-lines
import sqlite3
from flask import Flask, jsonify, session, request, send_from_directory
from flask_cors import CORS
from flasgger import Swagger
from pets import (
    get_pets,
    pet_details,
    pet_filter,
    create_pet,
    delete_pet
)
from adoption import (
    create_adoption,
    update_approval_adoption,
    get_user_adoptions,
    get_all_adoptions
)
from bookmarks import (
    add_bookmark,
    get_user_bookmarks,
    delete_bookmark,
    is_bookmarked
)
from notifications import (
    notification,
    get_notification
)
from question import (
    submit_questionnaire,
    update_approval,
    get_all_questionnaires,
    get_pending_questionnaires
)
from login import logins


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

CORS(app, supports_credentials=True, origins=["http://localhost:5173"])

swagger = Swagger(app)
app.secret_key = "group19"

@app.route('/api/pets/all', methods=['GET'])
def all_pets():
    """
    Get all pets information
    ---
    responses:
      200:
        description: A list of all pets
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              name:
                type: string
                example: "Fido"
              type:
                type: string
                example: "Dog"
              breed:
                type: string
                example: "Golden Retriever"
              age:
                type: integer
                example: 3
              description:
                type: string
                example: "Friendly and playful"
      500:
        description: Internal server error
        schema:
          type: object
          properties:
            error:
              type: string
              example: Internal Server Error
    """
    return get_pets()

@app.route('/api/pets/<int:pet_id>', methods=['GET'])
def one_pet(pet_id):
    """
    Get info for one pet by ID
    ---
    parameters:
      - name: pet_id
        in: path
        type: integer
        required: true
        description: ID of the pet to retrieve
    responses:
      200:
        description: Pet data returned successfully
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            name:
              type: string
              example: "Fido"
            type:
              type: string
              example: "Dog"
            breed:
              type: string
              example: "Golden Retriever"
            age:
              type: integer
              example: 3
            description:
              type: string
              example: "Friendly and playful"
      404:
        description: Pet not found
        schema:
          type: object
          properties:
            error:
              type: string
              example: Pet not found
      500:
        description: Internal server error
        schema:
          type: object
          properties:
            error:
              type: string
              example: Internal Server Error
    """
    return pet_details(pet_id)

@app.route('/api/pets', methods=['GET'])
def filter_all():
    """
    Filter pets based on user input
    ---
    parameters:
      - name: name
        in: query
        type: string
        required: false
        description: Name of the pet
      - name: breed
        in: query
        type: string
        required: false
        description: Breed of the pet
      - name: age
        in: query
        type: integer
        required: false
        description: Age of the pet
      - name: temperament
        in: query
        type: integer
        required: false
        description: Temperament rating of the pet
    responses:
      200:
        description: List of pets that match the filter criteria
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 2
              name:
                type: string
                example: "Luna"
              breed:
                type: string
                example: "Tabby"
              age:
                type: integer
                example: 4
              temperament:
                type: integer
                example: 3
              pictureUrl:
                type: string
                example: "https://example.com/image.jpg"
      404:
        description: No pets matched the filter
        schema:
          type: object
          properties:
            error:
              type: string
              example: No pets found under those parameters
      500:
        description: Internal Server Error
        schema:
          type: object
          properties:
            error:
              type: string
              example: Internal Server Error
    """
    return pet_filter()

@app.route('/api/pets', methods=['POST'])
def add_pet():
    """
    Allow admin to add a new pet
    ---
    consumes:
      - application/json
    parameters:
      - in: body
        name: pet
        required: true
        schema:
          type: object
          required:
            - name
            - breed
            - age
            - temperament
            - picture_url
          properties:
            name:
              type: string
              example: "Milo"
            breed:
              type: string
              example: "Golden Retriever"
            age:
              type: integer
              example: 3
            temperament:
              type: integer
              example: 4
            picture_url:
              type: string
              example: "https://example.com/image.jpg"
    responses:
      201:
        description: Pet added successfully
        schema:
          type: object
          properties:
            name:
              type: string
            breed:
              type: string
            age:
              type: integer
            temperament:
              type: integer
            picture_url:
              type: string
      400:
        description: Missing required fields
        schema:
          type: object
          properties:
            error:
              type: string
              example: All areas are required
      500:
        description: Internal Server Error
        schema:
          type: object
          properties:
            error:
              type: string
              example: Internal Server Error
    """
    return create_pet()

@app.route('/api/pets/<int:pet_id>', methods=['DELETE'])
def remove_pet(pet_id):
    """
    Remove pet when adopted
    ---
    parameters:
      - in: path
        name: pet_id
        type: integer
        required: true
        description: ID of the pet to remove
    responses:
      200:
        description: Pet deleted successfully
        schema:
          type: object
          properties:
            message:
              type: string
              example: Pet with ID 5 has been deleted.
      404:
        description: Pet not found
        schema:
          type: object
          properties:
            error:
              type: string
              example: Pet not found
      500:
        description: Internal Server Error
        schema:
          type: object
          properties:
            error:
              type: string
              example: Internal Server Error
    """
    return delete_pet(pet_id)

@app.route('/adoptions/', methods=['POST'])
def create_adopt():
    """
    Create a new adoption request
    ---
    consumes:
      - application/json
    parameters:
      - in: body
        name: adoption
        required: true
        schema:
          type: object
          required:
            - user_id
            - pet_id
          properties:
            user_id:
              type: integer
              example: 1
            pet_id:
              type: integer
              example: 5
    responses:
      201:
        description: Adoption request created successfully
        schema:
          type: object
          properties:
            message:
              type: string
            user_id:
              type: integer
            pet_id:
              type: integer
            approval:
              type: string
              example: null
      400:
        description: Missing user_id or pet_id
        schema:
          type: object
          properties:
            error:
              type: string
      409:
        description: Adoption request already exists
        schema:
          type: object
          properties:
            error:
              type: string
      500:
        description: Database error
        schema:
          type: object
          properties:
            error:
              type: string
    """

    return create_adoption()

@app.route('/adoptions/approve', methods=['PUT'])
def update_adopt():
    """
    Approve or deny an adoption request
    ---
    consumes:
      - application/json
    parameters:
      - in: body
        name: approval
        required: true
        schema:
          type: object
          required:
            - user_id
            - pet_id
            - approval
          properties:
            user_id:
              type: integer
              example: 2
            pet_id:
              type: integer
              example: 8
            approval:
              type: integer
              enum: [0, 1]
              example: 1
    responses:
      200:
        description: Approval status updated successfully
        schema:
          type: object
          properties:
            message:
              type: string
      400:
        description: Missing or invalid input
        schema:
          type: object
          properties:
            error:
              type: string
      404:
        description: Adoption request not found
        schema:
          type: object
          properties:
            error:
              type: string
      500:
        description: Internal server error
        schema:
          type: object
          properties:
            error:
              type: string
    """

    return update_approval_adoption()

@app.route('/adoptions/<int:user_id>', methods=['GET'])
def get_u_adoptions(user_id):
    """
Get all adoptions submitted by a specific user
---
parameters:
  - name: user_id
    in: path
    type: integer
    required: true
    description: ID of the user
responses:
  200:
    description: List of user's adoption requests
    schema:
      type: array
      items:
        type: object
  404:
    description: No adoptions found for this user
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Internal server error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return get_user_adoptions(user_id)

@app.route('/adoptions/', methods=['GET'])
def get_all_adoption():
    """
Get all adoption requests
---
responses:
  200:
    description: List of all adoption requests
    schema:
      type: array
      items:
        type: object
  404:
    description: No adoption requests found
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Internal server error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return get_all_adoptions()

@app.route('/bookmarks', methods=['POST'])
def add_a_bookmark():
    """
Add a bookmark for the currently logged-in user
---
consumes:
  - application/json
parameters:
  - in: body
    name: bookmark
    required: true
    schema:
      type: object
      required:
        - pet_id
      properties:
        pet_id:
          type: integer
          example: 10
responses:
  201:
    description: Bookmark added
    schema:
      type: object
      properties:
        message:
          type: string
        user_id:
          type: integer
        pet_id:
          type: integer
  400:
    description: Missing pet_id
    schema:
      type: object
      properties:
        error:
          type: string
  401:
    description: User not logged in
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Database insertion failed
    schema:
      type: object
      properties:
        error:
          type: string
"""
    return add_bookmark()


@app.route('/bookmarks', methods=['GET'])
def get_my_bookmarks():
    """
Retrieve all bookmarks for the currently logged-in user
---
responses:
  200:
    description: List of bookmarks
    schema:
      type: array
      items:
        type: object
  401:
    description: User not logged in
    schema:
      type: object
      properties:
        error:
          type: string
  404:
    description: No bookmarks found for user
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Internal server error
    schema:
      type: object
      properties:
        error:
          type: string
"""
    if 'user_id' not in session:
        return jsonify({'error': 'User not logged in'}), 401
    return get_user_bookmarks(session['user_id'])


@app.route('/bookmarks', methods=['DELETE'])
def del_bookmark():
    """
Delete a bookmark for the currently logged-in user
---
consumes:
  - application/json
parameters:
  - in: body
    name: bookmark
    required: true
    schema:
      type: object
      required:
        - pet_id
      properties:
        pet_id:
          type: integer
          example: 7
responses:
  200:
    description: Bookmark deleted successfully
    schema:
      type: object
      properties:
        message:
          type: string
  400:
    description: Missing pet_id
    schema:
      type: object
      properties:
        error:
          type: string
  401:
    description: User not logged in
    schema:
      type: object
      properties:
        error:
          type: string
  404:
    description: Bookmark not found
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Database deletion failed
    schema:
      type: object
      properties:
        error:
          type: string
"""
    return delete_bookmark()

@app.route('/bookmarks/check', methods=['GET'])
def check_bookmark():
    """
    Check if a specific pet is bookmarked by the current user
    ---
    parameters:
      - in: query
        name: pet_id
        required: true
        type: integer
    responses:
      200:
        description: Bookmark status
        schema:
          type: object
          properties:
            isBookmarked:
              type: boolean
      400:
        description: Missing pet_id
        schema:
          type: object
          properties:
            error:
              type: string
      401:
        description: User not logged in
        schema:
          type: object
          properties:
            error:
              type: string
      500:
        description: Database error
        schema:
          type: object
          properties:
            error:
              type: string
    """
    return is_bookmarked()



@app.route('/notifications/', methods=['POST'])
def add_notif():
    """
Create a notification for a user
---
parameters:
  - name: n_type
    in: query
    type: string
    required: true
    description: Type of notification (e.g., 'adoption', 'questionnaire', 'questionnaire_approval')
  - name: user_id
    in: query
    type: integer
    required: true
    description: ID of the user
  - name: pet_id
    in: query
    type: integer
    required: false
    description: ID of the pet (optional, used to fetch pet name)
  - name: accept_refuse
    in: query
    type: string
    required: true
    description: Status of the action ('accept' or 'refuse')
responses:
  201:
    description: Notification created successfully
    schema:
      type: object
      properties:
        message:
          type: string
        user_id:
          type: string
        type:
          type: string
        status:
          type: string
        notification_message:
          type: string
  400:
    description: Missing or invalid parameters
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Database insertion or internal error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return notification()

@app.route('/notifications/<int:user_id>', methods=['GET'])
def get_u_notifs(user_id):
    """
Retrieve all notifications for a specific user
---
parameters:
  - name: user_id
    in: path
    type: integer
    required: true
    description: ID of the user
responses:
  200:
    description: List of notifications
    schema:
      type: array
      items:
        type: object
  404:
    description: No notifications found for user
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Internal server error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return get_notification(user_id)

@app.route('/questionnaire/', methods=['POST'])
def sub_questionnaire():
    """
    Submit a questionnaire for a user and auto-approve based on conditions
    --- 
    parameters:
      - name: user_id
        in: body
        type: integer
        required: true
        description: ID of the user
      - name: age
        in: body
        type: integer
        required: true
        description: Age of the user
      - name: ownedpetbefore
        in: body
        type: boolean
        required: true
        description: Whether the user has owned a pet before
      - name: govid
        in: body
        type: string
        required: true
        description: Government-issued ID of the user
      - name: address
        in: body
        type: string
        required: true
        description: Address of the user
    responses:
      201:
        description: Questionnaire submitted successfully, auto-approval set
        schema:
          type: object
          properties:
            message:
              type: string
            approval:
              type: string
      400:
        description: Missing required fields
        schema:
          type: object
          properties:
            error:
              type: string
      409:
        description: Questionnaire already submitted for this user
        schema:
          type: object
          properties:
            error:
              type: string
      500:
        description: Database error
        schema:
          type: object
          properties:
            error:
              type: string
    """
    return submit_questionnaire()


@app.route('/questionnaire/<int:user_id>', methods=['PUT'])
def up_approval(user_id):
    """
Update the approval status of a questionnaire for a specific user
---
parameters:
  - name: user_id
    in: path
    type: integer
    required: true
    description: ID of the user
  - name: approval
    in: body
    type: integer
    required: true
    description: Approval status (0 for rejected, 1 for approved)
responses:
  200:
    description: Approval status updated successfully
    schema:
      type: object
      properties:
        message:
          type: string
  400:
    description: Invalid approval status
    schema:
      type: object
      properties:
        error:
          type: string
  404:
    description: Questionnaire not found for the user
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Database error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return update_approval(user_id)

@app.route('/questionnaire/', methods=['GET'])
def all_questionnaire():
    """
Retrieve all questionnaire submissions
---
responses:
  200:
    description: List of all questionnaires
    schema:
      type: array
      items:
        type: object
  404:
    description: No questionnaire records found
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Internal server error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return get_all_questionnaires()

@app.route('/questionnaire/pending', methods=['GET'])
def pending_questionnaire():
    """
Retrieve all questionnaires that are pending approval (approval is NULL)
---
responses:
  200:
    description: List of pending questionnaires
    schema:
      type: array
      items:
        type: object
  404:
    description: No pending questionnaires found
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Internal server error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return get_pending_questionnaires()

@app.route('/login', methods=['POST'])
def login_function():
    """
User login authentication
---
parameters:
  - name: username
    in: body
    type: string
    required: true
    description: The username of the user trying to log in
  - name: password
    in: body
    type: string
    required: true
    description: The password for the user login
responses:
  200:
    description: Login successful
    schema:
      type: object
      properties:
        message:
          type: string
  400:
    description: Missing username or password
    schema:
      type: object
      properties:
        error:
          type: string
  401:
    description: Invalid username or password
    schema:
      type: object
      properties:
        error:
          type: string
  500:
    description: Internal server error
    schema:
      type: object
      properties:
        error:
          type: string
"""

    return logins()

@app.route('/api/session', methods=['GET'])
def check_session():
    """
    Check the current session to see if the user is logged in.
    ---
    responses:
      200:
        description: Session status retrieved successfully
        schema:
          type: object
          properties:
            is_logged_in:
              type: boolean
              example: true
            user_id:
              type: integer
              example: 1
            username:
              type: string
              example: "johndoe"
      401:
        description: User is not logged in
        schema:
          type: object
          properties:
            is_logged_in:
              type: boolean
              example: false
    """
    if 'user_id' in session:
        return jsonify({
            'is_logged_in': True,
            'user_id': session['user_id'],
            'username': session.get('username')
        })
    return jsonify({'is_logged_in': False}), 200


@app.route('/api/logout', methods=['POST'])
def logout():
    """
Log out the current user by clearing the session.
---
responses:
  200:
    description: The user has been successfully logged out
    schema:
      type: object
      properties:
        message:
          type: string
          example: 'Logged out successfully'
  401:
    description: The user is not logged in, so no logout action is needed
    schema:
      type: object
      properties:
        message:
          type: string
          example: 'Not logged in'
"""

    session.clear()
    return jsonify({'message': 'Logged out successfully'}), 200
@app.route('/test-db', methods=['GET'])
def test_db():
    """display users in the database"""
    conn = sqlite3.connect('pets_adoption.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return jsonify(users)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port= 5000)
