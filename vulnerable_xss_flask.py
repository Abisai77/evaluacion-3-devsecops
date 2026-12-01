from flask import Flask, request, render_template_string
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    # SOLUCIÓN: Obtener la entrada del usuario de manera limpia
    user_input = request.args.get('input', '')

    # PREVENCIÓN: Se utiliza 'escape()' de MarkupSafe para codificar caracteres especiales HTML
    # de forma explícita (< -> &lt;, > -> &gt;), convirtiendo cualquier código inyectado en texto plano seguro.
    safe_input = escape(user_input)

    # Retorno seguro usando codificación de caracteres
    return f'<h1>{safe_input}</h1>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
