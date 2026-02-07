from flask import Flask, jsonify, request
import os
import psutil
import subprocess

app = Flask(__name__)


# Route: Get system info (simulate Linux)
@app.route('/system', methods=['GET'])
def get_system_info():
    info = {
        'cpu_percent': psutil.cpu_percent(interval=1),
        'memory': psutil.virtual_memory()._asdict(),
        'uptime': psutil.boot_time()
    }
    return jsonify(info)


# Route: List files in a directory
@app.route('/ls', methods=['GET'])
def list_files():
    path = request.args.get('path', '.')

    try:
        files = os.listdir(path)
        return jsonify({'path':path, 'files': files})
    except Exception as e:
        return jsonify({'error':str(e)}), 400

# # Route: Read a file
@app.route('/cat', methods=['GET'])
def read_file():
    path = request.args.get('file')
    if not path:
        return jsonify({'error': 'file parameter is required'}), 400
    try: 
        with open(path, 'r') as f:
            content = f.read()
        return jsonify({'file': path, 'content': content})
    except Exception as e:
        return jsonify({'error: str(e)'}), 400
    

# # Route: Execute a Linux command
@app.route('/exec', methods=['POST'])
def exec_command():
    data = request.json
    command = data.get('command')
    if not command:
        return jsonify({'error':' command is required' }), 400
    try:
        output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, text=True)
        return jsonify({'command': command, 'output': output})
    except subprocess.CalledProcessError as e:
        return jsonify({'command': command, 'error': e.output}), 400
    

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)