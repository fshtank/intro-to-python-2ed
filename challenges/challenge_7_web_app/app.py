from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

    # return render_template('index.html')

@app.route('/submit', methods=['GET'])
def submit():
    return 'Submitted !!!!  '

if __name__ == '__main__':
    app.run(debug=True, port=8080)
