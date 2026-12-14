import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    app_url = os.getenv('APP_URL', 'http://localhost:8501')
    return render_template('index.html', app_url=app_url)

if __name__ == '__main__':
    app.run(debug=True, port=5002)
