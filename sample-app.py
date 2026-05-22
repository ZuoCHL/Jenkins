from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "Alo profe aqui deberia funcionar todo"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6789)
