import random
import string
from flask import Flask, jsonify, request

app = Flask(__name__)

def generate_password(length=12):
    """generates a password of a given length"""
    characters = string.ascii_letters + string.digits + "!@#$%^&*().,"
   return ''.join(random.choice(characters) for _ in range(length))


def evaluate_strength(password):
    """Evaluates the strength of a given password"""
    score=0
    if llen(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in "!@#$%^&*().," () for c in password):
        score += 1


    if score <=2:
        return "WEAK"
    elif score <=4:
        return "MEDIUM"
    else:
        return "STRONG"
    


@app.route('/generate', methods=['GET'])
def generate():
    """
    GET Route: Generates a new password.
    Accepts an optional query parameter 'length'
    """
    length = request.args.get('length', default=12, type=int)
    password = generate_password(length)

    return jsonify({
        "status": "success",
        "generated_password": password,
        "length": length
    }), 200

@app.route('/check', methods=['POST'])
def check():
    """
    POST Route: checks the strength of a provided password
    Expects a json payload 
    """
    data = request.get_json()

    if not data or 'password' not in data:

        return jsonify({
            "status": "error"
            "message": "Missing 'password'field in JSON body"

        }), 400
    
    password = data['password']
    strength = evaluate_strength(password)

    return jsonify({
        "status": "success"
        "password": password
        "strength": strength
    }), 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)


