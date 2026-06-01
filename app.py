from http.server import BaseHTTPRequestHandler, HTTPServer
from modules.static import serve_static
from lib.var import mime, headers, status
from logging import info
import logging



def configure():
    logging.basicConfig(level=logging.DEBUG)
    HOSTNAME = "127.0.0.1"
    PORT = input("Enter a host port: ")
    return (HOSTNAME, int(PORT))

class Handler(BaseHTTPRequestHandler):
    def _set_logger(self): 
        logging.info("[HTTP]\nMETHOD: GET \nPATH: %s \nHEADERS: %s\n ", str(self.path), str(self.headers))
    def _set_html_response(self):
        self.send_response(200)
        self.send_header(headers['ctype'], mime['html'])
    def _set_json_response(self):
        self.send_response(200)
        self.send_header(headers['ctype'], mime['json'])
    def _set_byte_response(self):
        self.send_response(200)
        self.send_header(headers['ctype'], mime['byte'])
    def do_GET(self):
        if path == "/static/":
            serve_static()

        if path == "/":
            self._set_logger()
            self._set_html_response()
            self.end_headers()
            html = """
             <html>
               <head>
                 <title>Home</titl>
                 <link rel="stylesheet" type="text/css" href="http://{}:{}/static/test.css"
               </head>
               <body>
                 <h1>Index In Python [FROM SCRATCH]</h1>  
               </body>
             </html>
             """.format(address[0], address[1])
            self.wfile.write(html.encode("utf-8"))



def start():
    address = configure()
    info('[HTTP] Serving on http://{}:{}'.format(address[0], address[1]))
    server = HTTPServer(address, Handler)
    try: 
        server.serve_forever()
    except KeyboardInterrupt:
        pass 
    server.server_close()
    info('[HTTP] Shutting down server...')
    

start()
