from flask import Flask

app = Flask(__name__)

@app.route('/')
def welcome():
    return "Welcome to My Application!"
@app.route('/bcode')
def bcode():
    return_redirect(ur_for('/bcode.py')
@app.route('/Surl')
def bcode():
    return_redirect(ur_for('/bcode.py')
if __name__ == '__main__':
    app.run(debug=True)
