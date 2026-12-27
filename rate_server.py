"""A slow, unreliable exchange-rate service for practice. The rates are invented."""
import json, random, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

RATES = {"EUR": 1.0, "SEK": .088, "NOK": .085, "DKK": .134, "PLN": .235, "JPY": .0061, "INR": .0108, "BRL": .162,
         "CAD": .64, "MXN": .048, "TRY": .023, "BDT": .0077, "CHF": 1.07, "AUD": .57}
rnd = random.Random(3)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        time.sleep(0.5)
        ok = rnd.random() > 0.15
        self.send_response(200 if ok else 503)
        self.end_headers()
        if ok:
            self.wfile.write(json.dumps(RATES[self.path[1:]]).encode())
    def log_message(self, *a):
        pass

ThreadingHTTPServer(("127.0.0.1", 8123), Handler).serve_forever()
