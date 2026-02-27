from flask import Flask, render_template, request, session, redirect, url_for, jsonify
import requests

app = Flask(__name__)
app.secret_key = 'my_secret_key'


API_URL = "HERE YOUR API PUBLIC URL/chat"

@app.route('/', methods=['GET'])
def index():
    if 'chat_history' not in session:
        session['chat_history'] = []
    return render_template('index.html', chat_history=session['chat_history'])

@app.route('/send_message', methods=['POST'])
def send_message():
    data = request.get_json()
    user_input = data.get('message', '')


    session['chat_history'].append({'user': user_input, 'bot': 'Responding...'})
    session.modified = True

    try:
        res = requests.post(API_URL, json={"prompt": user_input})
        if res.status_code == 200:
            model_response = res.json().get("response", "No response found")
        else:
            model_response = f" Connection Error: {res.status_code}"
    except Exception as e:
        model_response = f"Connection Error: {str(e)}"


    session['chat_history'][-1]['bot'] = model_response
    session.modified = True

    return jsonify({"response": model_response})

if __name__ == '__main__':
    app.run(debug=True)
