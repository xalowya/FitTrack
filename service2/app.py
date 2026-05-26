from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return {"service": "calorie-service", "status": "running"}

@app.route('/bmr')
def get_bmr():
    response = requests.get('http://service1:5001/user')
    user_data = response.json()
    
    weight = user_data['weight']
    height = user_data['height']
    age = user_data['age']
    bmr = 10 * weight + 6.25 * height - 5 * age - 161
    
    return jsonify({
        "user": user_data['name'],
        "weight": weight,
        "height": height,
        "age": age,
        "bmr": round(bmr, 2),
        "message": f"{user_data['name']}, ваша норма калорий: {round(bmr)} ккал/день"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)