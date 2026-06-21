from flask import Flask, jsonify
import datetime, socket

app = Flask(__name__)

@app.route('/api/v1/info')
def get_info():
    return jsonify({
        'time' : datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'hostname' : socket.gethostname(),
        'ip_address' : socket.gethostbyname(socket.gethostname()),
    })

@app.route('/api/v1/health')
def get_health():
    return jsonify({
        'status' : 'up and running'
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)