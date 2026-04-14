from flask import Flask 
app = Flask(__name__)


@app.route('/')
def welcome():
    return "hello"


@app.route('/hello')
def hello():
    return "weldddsdfgdgcm"

import controller.user_controller as user_controller
if __name__ == "__main__":
    app.run(debug=True)