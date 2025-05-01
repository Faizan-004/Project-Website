#pylint: disable=duplicate-code
#this was causing serious issues when it shouldn't
import sqlite3
from flask import jsonify, request

def get_db_connection():
    conn = sqlite3.connect('pets_adoption.db')
    conn.row_factory = sqlite3.Row
    return conn

#returning all pets
def get_pets():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM pets")
        pets = cursor.fetchall()

        pet_list = []
        for row in pets:
            pet = dict(row)

            # Ensure picture_url is a non-empty string
            pic = pet.get('picture_url', '').strip()
            pet['picture_url'] = pic if pic else 'placeholder.jpg'

            pet_list.append(pet)

        return jsonify(pet_list), 200

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
    finally:
        conn.close()


#returning pet by specific ID
def pet_details(pet_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM pets WHERE id = ?", (pet_id,))
        pet = cursor.fetchone()
        if pet is None:
            return jsonify({'error': 'Pet not found'}), 404
        return jsonify(dict(pet)), 200
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
    finally:
        conn.close()

#Dynamic filter, if no argument of field is passed it will not filter by that field
def pet_filter():
    "dynamic filter for pet data"
    name = request.args.get('name')
    breed = request.args.get('breed')
    age = request.args.get('age')
    temperament = request.args.get('temperament')

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # Base query for dynamic filter
        query = "SELECT id, name, breed, age, temperament, pictureUrl FROM pets WHERE 1=1"
        params = []

        # Add conditions to the query based on the filters provided
        if name:
            query += " AND name = ?"
            params.append(name)
        if breed:
            query += " AND breed = ?"
            params.append(breed)
        if age:
            query += " AND age = ?"
            params.append(int(age))
        if temperament:
            query += " AND temperament = ?"
            params.append(int(temperament))

        # Execute the query with the parameters
        cursor.execute(query, params)
        filtered_pet = cursor.fetchall()
        pet_list = [dict(row) for row in filtered_pet]
        if not pet_list:
            return jsonify({'error': 'No pets found under those parameters'}), 404
        return jsonify(pet_list), 200
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
    finally:
        conn.close()

#create pet, ID will auto increment to next unused ID
def create_pet():
    new_pet = request.get_json()
    name = new_pet.get('name')
    breed = new_pet.get('breed')
    age = new_pet.get('age')
    temperament = new_pet.get('temperament')
    picture_url = new_pet.get('picture_url')

    if not name or not breed or not age or not temperament or not picture_url:
        return jsonify({'error': 'All areas are required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    try:

        cursor.execute(
            "INSERT INTO pets (name, breed, age, temperament, pictureUrl) VALUES (?, ?, ?, ?, ?)",
            (name, breed, int(age), int(temperament), picture_url)
        )
        conn.commit()
        conn.close()

        return jsonify(new_pet), 201
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
    finally:
        conn.close()


#Delete pet by ID
def delete_pet(pet_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM pets WHERE id = ?", (pet_id,))
        conn.commit()

    # Check if any rows were affected (i.e., a pet was deleted)
        if cursor.rowcount > 0:
            conn.close()
            return jsonify({"message": f"Pet with ID {pet_id} has been deleted."}), 200
        if cursor.rowcount == 0:
            conn.close()
        return jsonify({"error": "Pet not found"}), 404
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'Internal Server Error'}), 500
    finally:
        conn.close()
