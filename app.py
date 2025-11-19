from flask import Flask, render_template, request, send_file, jsonify
import os
from video_downloader import download_video_or_audio

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/download', methods=['POST'])
def download():
    data = request.json
    url = data.get('url')
    format_type = data.get('format', 'mp4')
    
    if not url:
        return jsonify({'error': 'URL is required'}), 400

    try:
        # Download to a temporary directory or specific downloads folder
        # We'll use the default 'downloads' folder for now
        file_path = download_video_or_audio(url, download_type=format_type)
        
        if not file_path or not os.path.exists(file_path):
             return jsonify({'error': 'Download failed'}), 500

        # Return the file to the user
        # as_attachment=True forces download
        return send_file(file_path, as_attachment=True)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
