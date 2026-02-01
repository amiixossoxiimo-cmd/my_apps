from flask import Flask
import sys

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Datadog APM Test!"

@app.route('/error')
def error():
    raise ValueError("This is a test error for Datadog!")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
