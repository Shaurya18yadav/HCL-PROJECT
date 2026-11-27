"""
Vercel Serverless Entrypoint for IT Help-Desk Dashboard
Serves the executive analytics dashboard on Vercel serverless platform.
Compatible with both WSGI (app) and BaseHTTPRequestHandler (handler).
"""

import os
from http.server import BaseHTTPRequestHandler

def get_dashboard_html():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(current_dir, "index.html")
    if os.path.exists(html_path):
        with open(html_path, "rb") as f:
            return f.read()
    return b"<h1>IT ServiceDesk Operations Hub</h1><p>Dashboard is initializing...</p>"

# 1. BaseHTTPRequestHandler interface (Vercel standard)
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        content = get_dashboard_html()
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(content)))
        self.end_headers()
        self.wfile.write(content)

# 2. WSGI interface (app callable)
def app(environ, start_response):
    content = get_dashboard_html()
    status = '200 OK'
    headers = [
        ('Content-Type', 'text/html; charset=utf-8'),
        ('Content-Length', str(len(content)))
    ]
    start_response(status, headers)
    return [content]
