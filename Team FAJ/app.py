from flask import Flask, render_template_string, request
from flask_socketio import SocketIO, emit
import random
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)
app.config['SECRET_KEY'] = '4f9c85a83caaa63d21ad582711a3bded'

# Initialize SocketIO with proper configuration
socketio = SocketIO(
    app,
    cors_allowed_origins="*",
    logger=True,
    engineio_logger=True,
    async_mode='threading'
)

users = {}

# Read the HTML file
with open('index.html', 'r', encoding='utf-8') as f:
    HTML_TEMPLATE = f.read()

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@socketio.on('connect')
def handle_connect():
    username = f"Anonymous"
    users[request.sid] = username
    logging.info(f"✅ Client {request.sid[:8]} connected as {username}")
    
    # Send confirmation back to client
    emit('connection_success', {'username': username})

@socketio.on('send_message')
def handle_send_message(data):
    username = users.get(request.sid, "Anonymous")
    message = data.get('msg', '').strip()
    
    if not message:
        logging.warning(f"⚠️  Empty message from {username}")
        return
    
    logging.info(f"📨 {username}: {message}")
    
    # Broadcast to all clients
    emit('receive_message', {
        'sender': username,
        'message': message
    }, broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():
    username = users.pop(request.sid, "Anonymous")
    logging.warning(f"🛑 {username} ({request.sid[:8]}) disconnected")

@socketio.on_error_default
def default_error_handler(e):
    logging.error(f"❌ SocketIO Error: {str(e)}")

if __name__ == '__main__':
    logging.info("=" * 60)
    logging.info("🚀 Starting Flask-SocketIO Chat Server")
    logging.info("🌐 Open: http://127.0.0.1:5500")
    logging.info("=" * 60)
    
    socketio.run(
        app,
        debug=True,
        host='127.0.0.1',
        port=5500,
        allow_unsafe_werkzeug=True,
        use_reloader=False  # Prevents double initialization
    )