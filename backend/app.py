from flask import Flask, jsonify, request

app = Flask(__name__)

donors = [
    {"id": 1, "name": "Alice", "blood": "A+"},
    {"id": 2, "name": "Bob", "blood": "B-"}
]

@app.route("/api/donors", methods=["GET"])
def get_donors():
    return jsonify(donors)

@app.route("/api/donors", methods=["POST"])
def add_donor():
    data = request.json
    new_donor = {
        "id": len(donors) + 1,
        "name": data.get("name"),
        "blood": data.get("blood")
    }
    donors.append(new_donor)
    return jsonify(new_donor), 201

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
