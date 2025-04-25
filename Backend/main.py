from flask import Flask
from flask_cors import CORS
from pets import get_pets, pet_details, pet_filter, create_pet, delete_pet
from adoption import create_adoption, update_approval_adoption, get_user_adoptions, get_all_adoptions
from bookmarks import add_bookmark, get_user_bookmarks, delete_bookmark
from notifications import notification, get_notification
from question import submit_questionnaire, update_approval, get_all_questionnaires, get_pending_questionnaires
from login import logins

app = Flask(__name__)

CORS(app, origins=["http://localhost:5173"])

@app.route('/api/pets/all', methods=['GET'])
def all_pets():
    return get_pets()

@app.route('/api/pets/<int:pet_id>', methods=['GET'])
def one_pet(pet_id):
    return pet_details(pet_id)

@app.route('/api/pets', methods=['GET'])
def filter_all():
    return pet_filter()

@app.route('/api/pets', methods=['POST'])
def add_pet():
    return create_pet()

@app.route('/api/pets/<int:pet_id>', methods=['DELETE'])
def remove_pet(pet_id):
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

if __name__ == '__main__':
    app.run(debug=True)
