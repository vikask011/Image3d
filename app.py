from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

SKETCHFAB_API_URL = "https://api.sketchfab.com/v3/search"
API_TOKEN = "bbbb1b4778fb4052b05d7a540c0c08a6"  # replace with your real Sketchfab API token

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    query = data.get("query", "car")

    headers = {"Authorization": f"Token {API_TOKEN}"}
    params = {"q": query, "type": "models", "downloadable": True}
    response = requests.get(SKETCHFAB_API_URL, headers=headers, params=params)

    if response.status_code == 200:
        results = response.json().get("results", [])
        if results:
            model_url = results[0]["embedUrl"]  # already an embed link
            return jsonify({"model_url": model_url})
        else:
            return jsonify({"error": "No model found"}), 404
    else:
        return jsonify({"error": "API request failed"}), 500

if __name__ == "__main__":
    app.run(debug=True)
