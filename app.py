from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_index_or_handle()

def render_index_or_handle():
    try:
        return render_template('index.html')
    except Exception as e:
        return f"Template error: {str(e)}"

@app.route('/api', methods=['POST', 'GET'])
def api_handler():
    # Điểm xử lý API chính cho ứng dụng
    try:
        data = request.json if request.is_json else request.form
        # Xử lý logic tại đây
        return jsonify({"status": "success", "message": "API Initialized successfully"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
