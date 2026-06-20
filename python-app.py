from http.server import BaseHTTPRequestHandler, HTTPServer

requests_total = 0

class ITI_Flask_Mock(BaseHTTPRequestHandler):
    def do_GET(self):
        global requests_total
        
        if self.path == '/':
            requests_total += 1
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write("Hello ITI to python app with prometheus monitoring".encode('utf-8'))
            
        elif self.path == '/metrics':
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; version=0.0.4; charset=utf-8')
            self.end_headers()
            
            response = "# HELP app_requests_total Total requests\n"
            response += "# TYPE app_requests_total counter\n"
            response += f"app_requests_total {requests_total}\n"
            self.wfile.write(response.encode('utf-8'))
            
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), ITI_Flask_Mock)
    print("Python Flask-Mock App started on port 5000...")
    server.serve_forever()
