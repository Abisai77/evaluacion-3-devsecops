import logging
from flask import Flask, request
from markupsafe import escape
from prometheus_flask_exporter import PrometheusMetrics

logging.basicConfig(
    filename='/tmp/flask_security.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.after_request
def add_security_headers(response):
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
    response.headers['Cross-Origin-Embedder-Policy'] = 'require-corp'
    return response

@app.route('/')
def index():
    raw_input = request.args.get('input', '')
    if any(tag in raw_input.lower() for tag in ['<script', 'onerror=', 'onload=', 'javascript:']):
        logging.warning(f"INCIDENTE SEGURIDAD DETECTADO - Intento XSS bloqueado desde IP {request.remote_addr}: payload={raw_input}")
    else:
        logging.info(f"Peticion normal desde IP {request.remote_addr}: input={raw_input}")
    user_input = escape(raw_input)
    return f'<h1>{user_input}</h1>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
