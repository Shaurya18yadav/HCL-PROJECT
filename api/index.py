"""
Vercel API Entrypoint for IT Help-Desk Dashboard
"""

import os
from http.server import BaseHTTPRequestHandler

def get_dashboard_html():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    html_path = os.path.join(parent_dir, "index.html")
    if os.path.exists(html_path):
        with open(html_path, "rb") as f:
            return f.read()
    return b"<h1>IT ServiceDesk Operations Hub</h1><p>Dashboard is online.</p>"

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        content = get_dashboard_html()
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(content)))
        self.end_headers()
        self.wfile.write(content)

def app(environ, start_response):
    content = get_dashboard_html()
    status = '200 OK'
    headers = [
        ('Content-Type', 'text/html; charset=utf-8'),
        ('Content-Length', str(len(content)))
    ]
    start_response(status, headers)
    return [content]
