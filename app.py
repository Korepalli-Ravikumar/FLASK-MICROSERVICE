from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Hello from Ravikumar's Microservice!",
        "status": "running",
        "version": "1.0"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route('/info')
def info():
    return jsonify({
        "developer": "Ravikumar Korepalli",
        "project": "Flask Microservice",
        "tech": ["Python", "Flask", "Docker", "Kubernetes"]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)