"""database initialization"""
# pylint: disable=redefined-outer-name
import sqlite3

def create_tables(conn):
    """create"""
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            breed TEXT,
            age INTEGER,
            temperament INTEGER,
            pictureUrl TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookmarks (
            user_id INTEGER,
            pet_id INTEGER
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS questionnaire (
            user_id INTEGER,
            pet_id INTEGER,
            age INTEGER,
            ownedpetbefore INTEGER,
            govid INTEGER,
            address TEXT,
            approval INTEGER
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS adoptions (
            user_id INTEGER,
            pet_id INTEGER,
            approval INTEGER
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notifications (
            user_id INTEGER,
            n_type TEXT,
            accept_refuse TEXT,
            message TEXT
        )
    ''')

    conn.commit()

def insert_sample_pets(conn):
    """sample data to use for testing"""
    cursor = conn.cursor()
    pet_data=[
    {"id": 1, "name": "Fluffy", "breed": "cat", "age": 7,
     "temperament": 2, "picture_url": "fluffy.jpg"},
    {"id": 2, "name": "Stella", "breed": "lab", "age": 1,
     "temperament": 7, "picture_url": "stella.jpg"},
    {"id": 3, "name": "Frank", "breed": "husky", "age": 4,
     "temperament": 5, "picture_url": "frank.jpeg"}]

    values = [
        (pet["name"], pet["breed"], pet["age"], pet["temperament"], pet["picture_url"])
        for pet in pet_data]

    cursor.executemany(
        "INSERT INTO pets (name, breed, age, temperament, pictureUrl) VALUES (?, ?, ?, ?, ?)",
        values
    )

    conn.commit()
def insert_sample_users(conn):
    """more samples"""
    user_data= [
        {"username": "alice", "password": "password123"},
        {"username": "bob", "password": "hunter2"},
        {"username": "carol", "password": "qwerty123"},
        {"username": "dave", "password": "idk"},
        {"username": "admin", "password": "secret"}
    ]

    cursor = conn.cursor()
    values = [(user["username"], user["password"]) for user in user_data]

    cursor.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        values)

    # Commit changes
    conn.commit()

if __name__ == "__main__":
    conn = sqlite3.connect('pets_adoption.db')
    create_tables(conn)
    insert_sample_pets(conn)
    insert_sample_users(conn)
    conn.close()
