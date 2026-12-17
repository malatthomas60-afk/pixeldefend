from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Serveur PixelDefend opérationnel",
        "status": "En attente du moteur IA"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
