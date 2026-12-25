import os,tempfile,threading
from pathlib import Path
import whisper
from flask import Flask,request,abort
from waitress import serve
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=16000000
model=whisper.load_model('/models/base.en.pt',device='cpu')
lock=threading.Lock()
@app.get('/health')
def health(): return {'status':'ready','model':'base.en'}
@app.get('/v1/models')
def models(): return {'object':'list','data':[{'id':'base.en','object':'model'}]}
@app.get('/')
def home(): return Path('index.html').read_text()
@app.post('/speech')
@app.post('/v1/audio/transcriptions')
def speech():
    if request.headers.get('Origin') not in (None,'http://localhost:8765','http://127.0.0.1:8765'): abort(403)
    if not request.files and request.headers.get('X-Local')!='1': abort(403)
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'audio'
        if 'file' in request.files: request.files['file'].save(p)
        else: p.write_bytes(request.get_data())
        with lock: result=model.transcribe(str(p),language='en',fp16=False)
    return {'text':result['text'].strip()}
serve(app,host='0.0.0.0',port=8080,max_request_body_size=16000000,inbuf_overflow=17000000)
