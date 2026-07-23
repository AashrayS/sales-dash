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
    <title>Jar Analytics | Sales Overview</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background-color: #F8FAFC;
            color: #0F172A;
            margin: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            padding: 20px;
        }
        .card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 20px;
            padding: 40px;
            max-width: 620px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
        }
        .badge {
            background: #EEF2FF;
            color: #4338CA;
            border: 1px solid #C7D2FE;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 700;
            display: inline-block;
            margin-bottom: 18px;
        }
        h1 {
            color: #0F172A;
            font-size: 24px;
            font-weight: 800;
            margin: 0 0 12px 0;
        }
        p {
            color: #475569;
            font-size: 14.5px;
            line-height: 1.6;
            margin-bottom: 24px;
        }
        .btn-group {
            display: flex;
            gap: 12px;
            justify-content: center;
            flex-wrap: wrap;
        }
        .btn-primary {
            background: linear-gradient(135deg, #6366F1, #4F46E5);
            color: #FFFFFF;
            font-weight: 700;
            padding: 13px 26px;
            border-radius: 12px;
            text-decoration: none;
            box-shadow: 0 4px 14px rgba(99, 102, 241, 0.35);
        }
        .btn-secondary {
            background: #F1F5F9;
            color: #0F172A;
            font-weight: 600;
            padding: 13px 22px;
            border-radius: 12px;
            text-decoration: none;
            border: 1px solid #CBD5E1;
        }
        .steps-box {
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 16px 20px;
            text-align: left;
            margin-top: 24px;
            font-size: 13px;
            color: #334155;
        }
        .steps-box ol {
            margin: 8px 0 0 0;
            padding-left: 20px;
        }
        .steps-box li {
            margin-bottom: 6px;
        }
    </style>
</head>
<body>
    <div class="card">
        <span class="badge">⚡ Jar Analytics Command Center</span>
        <h1>Launch Interactive Dashboard</h1>
        <p>Streamlit interactive dashboards require a persistent server process for real-time WebSocket filtering. Deploying on <b>Streamlit Community Cloud</b> (free) hosting takes less than 30 seconds!</p>
        
        <div class="btn-group">
            <a href="https://share.streamlit.io/deploy?repository=AashrayS/sales-dash&branch=main&mainModule=app.py" target="_blank" class="btn-primary">🚀 Deploy Live on Streamlit Cloud</a>
            <a href="https://github.com/AashrayS/sales-dash" target="_blank" class="btn-secondary">📁 View GitHub Repository</a>
        </div>

        <div class="steps-box">
            <strong>30-Second Streamlit Cloud Setup:</strong>
            <ol>
                <li>Click <b>Deploy Live on Streamlit Cloud</b> above.</li>
                <li>Sign in with your GitHub account.</li>
                <li>Click <b>Deploy!</b> — Your full interactive Streamlit dashboard will be live at <code>https://sales-dash.streamlit.app</code>!</li>
            </ol>
        </div>
    </div>
</body>
</html>"""
        self.wfile.write(html_content.encode('utf-8'))
        return

app = handler
application = handler
