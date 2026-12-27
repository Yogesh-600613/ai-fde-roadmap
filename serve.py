import argparse, json, os, tempfile, threading, webbrowser
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
ROOT=Path(__file__).resolve().parent
DATA=Path(os.environ.get('FDE_PROGRESS_DIR',str(Path.home()/'.ai-fde-roadmap')))
FILE=DATA/'progress.json'
PORT=8765
IDS={t['id'] for p in json.loads((ROOT/'roadmap.json').read_text(encoding='utf-8')) for b in p['branches'] for t in b['tasks']}
class Handler(BaseHTTPRequestHandler):
    def respond(self,code,obj,html=False):
        body=obj if html else json.dumps(obj).encode('utf-8')
        self.send_response(code); self.send_header('Content-Type',('text/html' if html else 'application/json')+'; charset=utf-8'); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
    def valid_host(self):
        return self.headers.get('Host') in ('127.0.0.1:8765','localhost:8765')
    def do_GET(self):
        if not self.valid_host(): return self.respond(403,{'error':'Invalid host'})
        if self.path=='/api/progress':
            try:
                exists=FILE.exists(); data=json.loads(FILE.read_text(encoding='utf-8')) if exists else {'completed':[]}
                if not isinstance(data.get('completed'),list): raise ValueError('Invalid saved data')
                return self.respond(200,{'format':'ai-fde-roadmap','exists':exists,'completed':data['completed']})
            except (OSError,ValueError,AttributeError,TypeError) as e: return self.respond(500,{'error':str(e)})
        if self.path in ('/','/index.html'): return self.respond(200,(ROOT/'index.html').read_bytes(),True)
        return self.respond(404,{'error':'Not found'})
    def do_PUT(self):
        if self.path!='/api/progress': return self.respond(404,{'error':'Not found'})
        if not self.valid_host() or self.headers.get('Origin')!='http://'+self.headers.get('Host','') or self.headers.get_content_type()!='application/json': return self.respond(403,{'error':'Invalid origin/content type'})
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=65536: raise ValueError('Invalid size')
            data=json.loads(self.rfile.read(n)); completed=data.get('completed')
            if data.get('version') not in (1,2) or not isinstance(completed,list) or not all(isinstance(x,str) and x in IDS for x in completed): raise ValueError('Invalid progress')
        except (ValueError,AttributeError,TypeError) as e: return self.respond(400,{'error':str(e)})
        temp=None
        try:
            DATA.mkdir(parents=True,exist_ok=True)
            with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=DATA,delete=False) as f:
                temp=Path(f.name); json.dump({'version':1,'completed':sorted(set(completed))},f,indent=2); f.flush(); os.fsync(f.fileno())
            os.replace(temp,FILE); return self.respond(200,{'saved':True})
        except OSError as e: return self.respond(500,{'error':str(e)})
        finally:
            if temp and temp.exists(): temp.unlink(missing_ok=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--no-browser',action='store_true'); args=parser.parse_args(); url=f'http://127.0.0.1:{PORT}/'
    try: server=HTTPServer(('127.0.0.1',PORT),Handler)
    except OSError as e:
        print(f'Cannot start: {e}. If already running, open {url}. Otherwise free port {PORT}.'); raise SystemExit(1)
    print(f'Roadmap: {url}\nProgress file: {FILE}\nKeep this window open. Ctrl+C to stop.',flush=True)
    if not args.no_browser: threading.Timer(.5,lambda:webbrowser.open(url)).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
