from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to ACEest Fitness & Gym"

@app.route("/members")
def members():
    return jsonify({
        "members": ["Akansha", "Ramya", "John", "Bikash", "Rama"]
    })

@app.route("/classes")
def classes():
    return jsonify({
        "classes": ["Yoga", "Cardio", "Strength"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)