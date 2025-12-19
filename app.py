from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(_name_)
app.config['SECRET_KEY'] = 'secret'
socketio = SocketIO(app)

shared_text = ""

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('text_update')
def handle_text(data):
    global shared_text
    shared_text = data
    emit('text_response', shared_text, broadcast=True)

if _name_ == '_main_':
    socketio.run(app, debug=True)