from flask import Flask, request, send_file
import edge_tts, asyncio, os, tempfile

app = Flask(__name__)

@app.route('/')
def home():
    return 'TTS Service is running!'

@app.route('/tts', methods=['POST'])
def tts():
    data = request.json
    text = data.get('text', 'مرحبا')
    voice = data.get('voice', 'ar-DZ-AminaNeural')
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
    asyncio.run(edge_tts.Communicate(text, voice).save(tmp.name))
    return send_file(tmp.name, mimetype='audio/mpeg')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
