from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/hello/<int:user_id>', methods=['GET'])
def hello_user(user_id):
    
    client_version = request.headers.get('X-Client-Version')
    if not client_version:
        return jsonify({"error": "X-Client-Version header is required"}), 400

    
    timestamp = request.args.get('timestamp')
    if timestamp:
        try:
            timestamp = int(timestamp)
        except ValueError:
            return jsonify({"error": "timestamp must be an integer"}), 400
    else:
        timestamp = int(datetime.now().timestamp())

    
    return jsonify({
        "user_id": user_id,
        "timestamp": timestamp,
        "client_version": client_version,
        "message": f"Hello {user_id}"
    })

if __name__ == '__main__':
    app.run(debug=True)
