from flask import Flask, request, jsonify

app = Flask(__name__)

# Fake cloud storage
cloud_database = []

@app.route('/upload', methods=['POST'])
def upload_data():
    data = request.json
    cloud_database.append(data)
    return jsonify({"message": "Data uploaded to cloud!", "data": data})

@app.route('/view', methods=['GET'])
def view_data():
    return jsonify(cloud_database)

if __name__ == "__main__":
    app.run(debug=True)