from flask import Flask, request, jsonify
from flask_cors import CORS
import threading
import subprocess

app = Flask(__name__)
CORS(app)

@app.route('/api/run', methods=['POST'])
def run_bot():
    data = request.json
    if not data or not data.get('studentId') or not data.get('password'):
        return jsonify({"message": "Missing credentials"}), 400
        
    sid = data['studentId']
    pw = data['password']
    
    def task():
        process = subprocess.Popen(
            ['python', 'bot.py'],
            stdin=subprocess.PIPE,
            text=True
        )
        process.communicate(input=f"{sid}\n{pw}\n1\n1\n")

    threading.Thread(target=task).start()
    return jsonify({"message": "Bot started in background!"}), 200

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <title>بوت فخر</title>
        <style>
            body { font-family: sans-serif; background: #0f172a; color: white; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
            .box { background: #1e293b; padding: 30px; border-radius: 10px; width: 300px; text-align: center; }
            input { width: 100%; padding: 10px; margin: 10px 0; border-radius: 5px; border: none; box-sizing: border-box; }
            button { width: 100%; padding: 10px; background: #38bdf8; color: white; border: none; border-radius: 5px; font-weight: bold; cursor: pointer; }
            #log { margin-top: 15px; color: #0f0; font-size: 12px; display: none; }
        </style>
    </head>
    <body>
        <div class="box">
            <h3>بوت فخر</h3>
            <input type="text" id="sid" placeholder="Student ID">
            <input type="password" id="pw" placeholder="Password">
            <button onclick="start()">ابدأ الحل</button>
            <div id="log"></div>
        </div>
        <script>
            async function start() {
                const log = document.getElementById('log');
                log.style.display = 'block';
                log.innerHTML = 'جاري التشغيل...';
                const res = await fetch('/api/run', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        studentId: document.getElementById('sid').value,
                        password: document.getElementById('pw').value
                    })
                });
                const data = await res.json();
                log.innerHTML = data.message;
            }
        </script>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
