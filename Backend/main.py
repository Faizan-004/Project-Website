from flask import Flask, jsonify, session
from flask_cors import CORS
from flasgger import Swagger
import sqlite3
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
    delete_bookmark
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
    return create_adoption()

@app.route('/adoptions/approve', methods=['PUT'])
def update_adopt():
    return update_approval_adoption()

@app.route('/adoptions/<int:user_id>', methods=['GET'])
def get_u_adoptions(user_id):
    return get_user_adoptions(user_id)

@app.route('/adoptions/', methods=['GET'])
def get_all_adoption():
    return get_all_adoptions()

@app.route('/bookmarks/', methods=['POST'])
def add_a_bookmark():
    return add_bookmark()

@app.route('/bookmarks/<int:user_id>', methods=['GET'])
def get_u_bookmark(user_id):
    return get_user_bookmarks(user_id)

@app.route('/bookmarks/', methods=['DELETE'])
def del_bookmark():
    return delete_bookmark()

@app.route('/notifications/', methods=['POST'])
def add_notif():
    return notification()

@app.route('/notifications/<int:user_id>', methods=['GET'])
def get_u_notifs(user_id):
    return get_notification(user_id)

@app.route('/questionnaire/', methods=['POST'])
def sub_questionnaire():
    return submit_questionnaire()

@app.route('/questionnaire/<int:user_id>', methods=['PUT'])
def up_approval(user_id):
    return update_approval(user_id)

@app.route('/questionnaire/', methods=['GET'])
def all_questionnaire():
    return get_all_questionnaires()

@app.route('/questionnaire/pending', methods=['GET'])
def pending_questionnaire():
    return get_pending_questionnaires()

@app.route('/login', methods=['POST'])
def login_function():
    return logins()

@app.route('/api/session', methods=['GET'])
def check_session():
  if 'user_id' in session:
    return jsonify({'message': f"Logged in as {session['username']}"})
  return jsonify({'message': 'Not logged in'}), 401

@app.route('/api/logout', methods=['POST'])
def logout():
  session.clear()
  return jsonify({'message': 'Logged out successfully'}), 200
@app.route('/test-db', methods=['GET'])
def test_db():
    conn = sqlite3.connect('pets_adoption.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return jsonify(users)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port= 5000)
