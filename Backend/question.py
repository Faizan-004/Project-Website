"""handles all needed flask imports"""
from flask import Flask, jsonify, request
from notifications import  notif_questionnaire
app = Flask(__name__)

def submit_questionnaire():
    """collected data when form is submitted"""
    data = request.get_json()
    over18 = data.get('over18')
    ownedpetbefore = data.get('ownedpetbefore')
    hasidandaddress = data.get('hasidandaddress')
    committed = data.get('committed')
    if None in [over18, ownedpetbefore, hasidandaddress, committed]:
        notif_questionnaire(0)
        return jsonify({"error": "All questions must be answered."}), 400
    #rejection
    if not over18 and not hasidandaddress:
        notif_questionnaire(0)
        return jsonify({
            "status": "rejected",
            "reason": "You must be at least 18 years old and provide valid ID/address."
        }), 403
    #rejection
    if not hasidandaddress:
        notif_questionnaire(0)
        return jsonify({
            "status": "rejected",
            "reason": "A valid government ID and proof of address are required."
        }), 403
    notif_questionnaire(1)  # 1 indicates successful submission
    return jsonify({
        "status": "accepted",
        "message": "Your adoption form was submitted successfully",
        "data": data
    }), 200
@app.route('/submit_questionnaire', methods=['POST'])
def route_submit_questionnaire():
    "route for testing"
    return submit_questionnaire()
