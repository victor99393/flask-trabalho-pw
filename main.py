from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Olá, mundo!</h1>
    <p>Projeto Flask da nossa dupla: Victor Augusto Oliveira Santos e Rithyê Amaral da Silva</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
