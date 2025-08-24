from flask import Flask, request, jsonify

app = Flask(__name__)

# Это будет наша "база данных". В реальном проекте здесь была бы настоящая БД.
messages = []

# Просто храним имена пользователей
users = set()

@app.route('/register', methods=['POST'])
def register_user():
    data = request.json
    username = data.get('username')
    if not username:
        return jsonify({'status': 'error', 'message': 'Username is required'}), 400
    if username in users:
        return jsonify({'status': 'error', 'message': 'Username already taken'}), 409

    users.add(username)
    return jsonify({'status': 'success', 'message': f'User "{username}" registered successfully'})

@app.route('/send_message', methods=['POST'])
def send_message():
    data = request.json
    username = data.get('username')
    message = data.get('message')

    if not username or not message:
        return jsonify({'status': 'error', 'message': 'Username and message are required'}), 400

    # Добавляем сообщение в список
    messages.append({'username': username, 'message': message})
    return jsonify({'status': 'success'})

@app.route('/get_messages', methods=['GET'])
def get_messages():
    return jsonify(messages)

if __name__ == '__main__':
    app.run(debug=True)