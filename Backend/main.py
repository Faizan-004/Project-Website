from flask import Flask
from flasgger import Swagger
from pets import get_pets, pet_details, pet_filter, create_pet, delete_pet
app = Flask(__name__)

swagger = Swagger(app)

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


if __name__ == '__main__':
    app.run(debug=True)
