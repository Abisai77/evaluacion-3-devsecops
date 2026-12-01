from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    # VULNERABILIDAD DETECTADA: Reflected Cross-Site Scripting (XSS Reflejado)
    # Descripción: Se obtiene el parámetro 'input' mediante la URL sin ninguna sanitización, 
    # validación ni codificación de caracteres especiales (<script>, onerror, etc.).
    user_input = request.args.get('input', '')

    # RIESGO DE SEGURIDAD: Inyección e interpretación de código HTML/JS en la cliente.
    # Descripción: Al retornar el valor usando f-strings directamente en la respuesta HTML, 
    # Flask omite el motor de plantillas (Jinja2) y no escapa los caracteres HTML.
    # Un atacante puede inyectar JavaScript malicioso (ej: ?input=<script>alert(document.cookie)</script>)
    # y ejecutarlo en el navegador de la víctima para robar tokens o cookies de sesión.
    return f'<h1>{user_input}</h1>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
