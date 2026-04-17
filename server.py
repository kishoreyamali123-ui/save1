#!/usr/bin/env python3

import subprocess
import threading
from flask import Flask

# Start the bot in a separate process
def start_bot():
    subprocess.Popen(['python3', 'main.py'])

# Start bot when server starts
bot_thread = threading.Thread(target=start_bot, daemon=True)
bot_thread.start()

# Create Flask app for health checks
app = Flask(__name__)

@app.route('/')
def health_check():
    return '<h1>Save Restricted Content Bot</h1><p>Bot is running successfully!</p>'

@app.route('/health')
def health():
    return 'OK'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
