from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Hello Jahnavi!</h1>
    <h2>My First Docker Project</h2>
    <p>Python Flask application deployed on AWS EC2.</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

