from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Name: Keisha Khimesara | AppID: 2407295 | Course: Software Developments | Class: Haddop"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)