from flask import Flask, render_template, request, jsonify
from chatbot import Chatbot
import nltk
nltk.download('punkt_tab')
app = Flask(__name__)
bot = Chatbot()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/get_response', methods=['POST'])
def chat():
    user_data = request.get_json()
    user_message = user_data.get('message', '')

    if not user_message.strip():
        return jsonify({'response': "Please enter a valid message."})

    bot_response = bot.get_response(user_message)
    return jsonify({'response': bot_response})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
