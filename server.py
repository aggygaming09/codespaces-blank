from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__, static_url_path='', static_folder='.')

@app.route('/')
def index():
    return send_from_directory('.', 'web.html')

@app.route('/api/submit', methods=['POST'])
def submit_form():
    full_name = request.form.get('fullname', '')
    email = request.form.get('email', '')
    password = request.form.get('password', '')
    accepted = request.form.get('accept') == 'on'
    file = request.files.get('document')

    file_name = file.filename if file and file.filename else None

    # Example processing can go here; for now we just echo back the data.
    return jsonify({
        'success': True,
        'fullName': full_name,
        'email': email,
        'accepted': accepted,
        'fileName': file_name,
        'message': 'Form received successfully.'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
