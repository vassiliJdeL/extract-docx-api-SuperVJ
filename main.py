from flask import Flask, request, jsonify
import requests
from docx import Document
from io import BytesIO

app = Flask(__name__)

@app.route('/', methods=['POST'])
def extract_text():
    data = request.get_json()
    url = data.get('file_url')
    if not url:
        return jsonify({'error': 'No file_url provided'}), 400

    try:
        response = requests.get(url)
        response.raise_for_status()
        doc = Document(BytesIO(response.content))
        text = '\n'.join([para.text for para in doc.paragraphs])
        return jsonify({'text': text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)