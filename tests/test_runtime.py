import json,threading,time,unittest,tempfile
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from runtime.vision import Provider,ProviderError,run,select_roles
from tools.build_adapters import main
from tools.validate_tasks import validate
class Handler(BaseHTTPRequestHandler):
    lock=threading.Lock();active=0;peak=0;fail=False
    def do_POST(self):
        body=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        with self.lock:
            type(self).active+=1;type(self).peak=max(type(self).peak,type(self).active)
        time.sleep(.08)
        with self.lock: type(self).active-=1
        if self.fail: self.send_error(503);return
        payload=json.dumps({'id':'test','model':body['model'],'choices':[{'message':{'content':'fixture output'}}],'usage':{'total_tokens':10}}).encode()
        self.send_response(200);self.end_headers();self.wfile.write(payload)
    def log_message(self,*args): pass
class RuntimeTests(unittest.TestCase):
    def setUp(self):
        Handler.peak=0;Handler.active=0;Handler.fail=False
        self.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
        self.client=Provider('fixture','http://127.0.0.1:%s/chat'%self.server.server_port,None,4)
    def tearDown(self): self.server.shutdown();self.server.server_close();self.thread.join()
    def test_parallel_and_review(self):
        r=run('API launch',self.client,['JARVIS','ULTRON'])
        self.assertEqual(r['calls'],4);self.assertEqual(r['status'],'pending_verification');self.assertEqual(set(r['workers']),{'JARVIS','ULTRON'});self.assertGreaterEqual(Handler.peak,2);self.assertIn('review',r)
    def test_blocked(self):
        Handler.fail=True;r=run('test',self.client,['EDITH']);self.assertEqual(r['status'],'blocked');self.assertNotIn('synthesis',r)
    def test_budget(self):
        self.client.max_calls=2
        with self.assertRaises(ValueError):run('test',self.client,['EDITH'])
        self.assertEqual(self.client.calls,0)
    def test_duplicate_role(self):
        with self.assertRaises(ValueError):run('test',self.client,['EDITH','EDITH'])
    def test_provider_cap(self):
        self.client.max_calls=1;self.client('system','prompt')
        with self.assertRaises(ProviderError): self.client('system','prompt')
    def test_route(self): self.assertEqual(select_roles('code and business'),['JARVIS','ULTRON'])
    def test_adapters(self):main(True)
    def test_task_cycle(self):
        def t(i,d):return dict(id=i,objective='test',owner='VISION',dependencies=d,allowed_actions=['read'],status='pending',evidence=[],acceptance_criteria=['test'],budget=dict(max_iterations=1,max_retries=0,max_cost=0))
        with self.assertRaises(ValueError):validate([t('a',['b']),t('b',['a'])])
if __name__=='__main__': unittest.main()
