from flask import Flask
app = Flask(__name__)
@app.route('/bookmarks')
def bookmark_pet(petid):
    try:
        bookmarks
        bookmarks.append(petid)
    except NameError:
        bookmarks = []
if __name__ == "__main__":
    app.run(debug=True)
    
    
