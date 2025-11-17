from flask import Flask, jsonify

app = Flask(__name__)

airport_db = {
    "EFHK": {"Name": "Helsinki-Vantaa Airport", "Location": "Helsinki"},
    "EGLL": {"Name": "Heathrow Airport", "Location": "London"},
    "KJFK": {"Name": "John F. Kennedy International Airport", "Location": "New York"},
    "EDDF": {"Name": "Frankfurt Airport", "Location": "Frankfurt"}
}

@app.route("/airport/<icao_code>", methods=["GET"])
def get_airport(icao_code):
    icao_code = icao_code.upper()
    if icao_code in airport_db:
        data = {
            "ICAO": icao_code,
            "Name": airport_db[icao_code]["Name"],
            "Location": airport_db[icao_code]["Location"]
        }
        return jsonify(data)
    else:
        return jsonify({"error": "Airport not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
