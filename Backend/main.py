from flask import Flask, request
from pets import get_pets, pet_details, pet_filter, create_pet, delete_pet
from question import submit_questionnaire
app = Flask(__name__)

petData = [
    {"id": 1, "name": "Fluffy", "breed": "cat", "temperament": 2, "picture_url": "url1"},
    {"id": 2, "name": "Stella", "breed": "lab", "temperament": 7, "picture_url": "url2"},
    {"id": 3, "name": "Frank", "breed": "golden retriever", "temperament": 5, "picture_url": "url3"}
]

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

@app.route('/api/adoption-form', methods=['POST'])
def submit_adoption_form():
    return submit_questionnaire()

if __name__ == '__main__':
    app.run(debug=True)
