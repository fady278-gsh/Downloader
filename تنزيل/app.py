from flask import Flask, render_template, request, jsonify
import yt_dlp
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_info', methods=['POST'])
def get_info():
    video_url = request.json.get('url')
    if not video_url:
        return jsonify({"error": "No URL provided"}), 400

    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            # استخراج الروابط المباشرة للجودات المختلفة
            formats = []
            for f in info.get('formats', []):
                if f.get('vcodec') != 'none': # فيديوهات فقط
                    formats.append({
                        'format_id': f.get('format_id'),
                        'resolution': f.get('resolution') or f.get('format_note'),
                        'url': f.get('url'), # الرابط المباشر للتحميل
                        'ext': f.get('ext')
                    })
            
            return jsonify({
                "title": info.get('title'),
                "formats": formats
            })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)