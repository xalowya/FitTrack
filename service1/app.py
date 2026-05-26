from flask import Flask
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return {"service": "user-service", "status": "running"}

@app.route('/user')
def get_user():
    return {
        "name": "Алина",
        "weight": 65,
        "height": 165,
        "age": 25
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)