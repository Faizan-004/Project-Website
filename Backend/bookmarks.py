"bookmarks.py"
from flask import Flask
app = Flask(__name__)

bookmarks = [1, 2]

@app.route('/bookmarks/<int:pet_id>')
def bookmark_pet(pet_id):
    """bookmarks pets"""
    global bookmarks  # pylint: disable=global-statement
    try:
        bookmarks.append(pet_id)
    except NameError:
        bookmarks = []
    return {"bookmarks": bookmarks}

if __name__ == "__main__":
    app.run(debug=True)
