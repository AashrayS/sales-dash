from http.server import BaseHTTPRequestHandler

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/favicon.ico':
            self.send_response(204)
            self.end_headers()
            return
            
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        
        html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jar Sales Analytics</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background-color: #0F172A;
            color: #F8FAFC;
            margin: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            background: #1E293B;
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 36px;
            max-width: 580px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        }
        h1 {
            color: #FFFFFF;
            font-size: 22px;
            margin-bottom: 12px;
        }
        p {
            color: #94A3B8;
            font-size: 14px;
            line-height: 1.6;
        }
        .badge {
            background: rgba(99, 102, 241, 0.15);
            color: #A5B4FC;
            border: 1px solid #6366F1;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 700;
            display: inline-block;
            margin-bottom: 16px;
        }
        .btn {
            display: inline-block;
            background: linear-gradient(135deg, #6366F1, #4F46E5);
            color: #FFFFFF;
            font-weight: 700;
            padding: 12px 24px;
            border-radius: 10px;
            text-decoration: none;
            margin-top: 20px;
            transition: all 0.2s ease;
        }
        .btn:hover {
            opacity: 0.9;
            transform: translateY(-1px);
        }
    </style>
</head>
<body>
    <div class="container">
        <span class="badge">⚡ Jar Analytics Command Center</span>
        <h1>Jar Sales Analytics Server Active</h1>
        <p>This repository is fully configured for <b>Streamlit Community Cloud</b>, <b>Render</b>, and <b>Docker</b> deployment with persistent WebSocket support.</p>
        <a href="https://github.com/AashrayS/sales-dash" target="_blank" class="btn">View GitHub Repository</a>
    </div>
</body>
</html>"""
        self.wfile.write(html_content.encode('utf-8'))
        return

app = handler
application = handler
