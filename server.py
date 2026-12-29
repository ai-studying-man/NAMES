from flask import Flask, request, abort, jsonify, Response
from pathlib import Path
import json, sqlite3, base64
app=Flask(__name__, static_folder='public',static_url_path='')
path=Path.home()/'.names.sqlite3'
with sqlite3.connect(path) as db:
    db.execute('CREATE TABLE IF NOT EXISTS book(id INTEGER PRIMARY KEY, data TEXT)')
@app.before_request
def guard():
    if request.host!='127.0.0.1:8765' or request.headers.get('Sec-Fetch-Site')=='cross-site':
        abort(403)
    if request.method=='PUT' and request.headers.get('Origin')!='http://127.0.0.1:8765':
        abort(403)
@app.get('/')
def index():
    return app.send_static_file('index.html')
@app.route('/api/state',methods=['GET','PUT'])
def state():
    with sqlite3.connect(path) as db:
        if request.method=='PUT':
            data=request.get_json()
            if not isinstance(data,dict) or not all(isinstance(data.get(k),list) for k in ('cards','cats')):
                abort(400)
            db.execute('INSERT OR REPLACE INTO book VALUES (1,?)',(json.dumps(data,ensure_ascii=False),))
            return jsonify(True)
        row=db.execute('SELECT data FROM book WHERE id=1').fetchone()
        return jsonify(json.loads(row[0]) if row else None)
@app.get('/api/image/<int:cid>')
def image(cid):
    data=state().get_json() or {}
    for c in data.get('cards',[]):
        if c['id']==cid and c['img']:
            return Response(base64.b64decode(c['img'].split(',')[1]),mimetype='image/jpeg',headers={'Cache-Control':'no-store'})
    abort(404)
if __name__=='__main__':
    app.run('127.0.0.1',8765)
