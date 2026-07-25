import random
import string
from flask import Flask, jsonify, request
from zxcvbn import zxcvbn

app = Flask(__name__)

def generate_password(length=12):
    """generates a password of a given length"""
    characters = string.ascii_letters + string.digits + "!@#$%^&*().,"
    return ''.join(random.choice(characters) for _ in range(length))


def evaluate_strength(password):
    """Evaluates the strength of a given password"""
    result = zxcvbn(password)
    score = result['score']
    
    strength_map = {
        0: "VERY_WEAK",
        1: "WEAK",
        2: "FAIR",
        3: "GOOD",
        4: "STRONG"
    }
    
    return strength_map[score]
    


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
            "status": "error",
            "message": "Missing 'password'field in JSON body"

        }), 400
    
    password = data['password']
    strength = evaluate_strength(password)

    return jsonify({
        "status": "success",
        "password": password,
        "strength": strength
    }), 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)