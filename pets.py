from flask import jsonify, request


petData = [
    {"id": 1, "name": "Fluffy", "breed": "cat", "temperament": 2, "pictureUrl": "url1"},
    {"id": 2, "name": "Stella", "breed": "lab", "temperament": 7, "pictureUrl": "url2"},
    {"id": 3, "name": "Frank", "breed": "golden retriever", "temperament": 5, "pictureUrl": "url3"}
]

#returning all pets
def get_pets():
    return jsonify(petData) 

#returning pet by specific ID
def pet_details(pet_id):
    filtered_pet = [pet for pet in petData if pet['id'] == pet_id]
    if filtered_pet:
        return jsonify(filtered_pet)
    else:
        return jsonify({"error": "No pets found with the given ID"}), 404

#Dynamic filter, if no argument of field is passed it will not filter by that field
def pet_filter():
    name = request.args.get('name')
    breed = request.args.get('breed')
    temperament = request.args.get('temperament')

    filtered_pet = petData

    if name:
        filtered_pet = [pet for pet in filtered_pet if pet['name'] == name]
    if breed:
        filtered_pet = [pet for pet in filtered_pet if pet['breed'] == breed]
    if temperament:
        filtered_pet = [pet for pet in filtered_pet if pet['temperament'] == int(temperament)]
    
    if filtered_pet:
        return jsonify(filtered_pet)
    else:
        return jsonify({"error": "No pets found under those parameters"}), 404

#create pet, ID will auto increment to next unused ID
def create_pet():
    new_pet = request.get_json()
    name = new_pet.get('name')
    breed = new_pet.get('breed')
    temperament = new_pet.get('temperament')
    pictureUrl = new_pet.get('pictureUrl')

    if not name or not breed or not temperament or not pictureUrl:
        return jsonify({'error': 'all areas are required'}), 400
    else:
        new_id = max(pet['id'] for pet in petData) + 1 if petData else 1
        new_pet['id'] = new_id
        petData.append(new_pet)
        return jsonify(new_pet), 201

#Delete pet by ID
def delete_pet(pet_id):
    global petData  
    pet_to_delete = next((pet for pet in petData if pet['id'] == pet_id), None)
    
    if pet_to_delete:
        petData[:] = [pet for pet in petData if pet['id'] != pet_id]
        return jsonify({"message": f"Pet with ID {pet_id} has been deleted."}), 200
    else:
        return jsonify({"error": "Pet not found"}), 404