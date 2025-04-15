"notifications.py"
from flask import Flask
app = Flask(__name__)
@app.route('/notifications')
def notif_adopt(n):
    "adopt noti"
    if n==1:
        return '<h1>You have officially adopted {pet_name}</h1>'
    return '<h1>This pet is currently unavailable for adoption'
def notif_questionnaire(m):
    "questionnaire noti"
    if m==1:
        return '<h1>Your questionnaire has been successfully submitted </h1>' \
    '<h1>and is under review</h1>'
    else:
        return '<h>An issue has been encounter when submitting your questionnaire'
def notif_adopter(a):
    "adopter noti"
    if a==1:
        return '<h1>Congratulations! You have been approved to as an adopter</h1>'
    else:
        return '<h1>After careful review,</h1>' \
        '<h1>we cannot approve you as an adopter at this time</h1>'
if __name__ == "__main__":
    app.run(debug=True)
