from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    # VULNERABILIDAD DETECTADA: Reflected Cross-Site Scripting (XSS Reflejado)
    user_input = request.args.get('input', '')
    return f'<h1>{user_input}</h1>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
