from flask import Flask
app = Flask(__name__)
@app.route('/notifications')
def notif_adopt(n):
    if n==1:
        return '<h1>You have officially adopted {pet_name}</h1>'
    else:
        return '<h1>This pet is currently unavailable for adoption'
def notif_questionnaire(m):
    if m==1:
        return '<h1>Your questionnaire has been successfully submitted and is under review</h1>'
    else:
        return '<h>An issue has been encounter when submitting your questionnaire'
def notif_adopter(a):
    if a==1:
        return '<h1>Congratulations! You have been approved to as an adopter</h1>'
    else:
        return '<h1>After careful review, we cannot approve you as an adopter at this time</h1>'
if __name__ == "__main__":
    app.run(debug=True)
    