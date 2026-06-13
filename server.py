import http.server
import socketserver
import sys
import urllib.request
import urllib.parse
import json

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8002

def translate_text_with_mymemory(text, from_lang='ja', target_lang='en'):
    # MyMemory API用の通信URLを構築
    langpair = f"{from_lang}|{target_lang}"
    params = urllib.parse.urlencode({'q': text, 'langpair': langpair})
    url = f"https://api.mymemory.translated.net/get?{params}"
    
    req = urllib.request.Request(url)
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            # 翻訳結果を抜き出して返す
            return result['responseData']['translatedText']
    except Exception as e:
        return "Translation Error"

class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = http.server.SimpleHTTPRequestHandler.extensions_map.copy()
    extensions_map.update({
        '.json': 'application/manifest+json',
        '.js': 'application/javascript',
        '.svg': 'image/svg+xml'
    })
    
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        if parsed_path.path == '/translate':
            query = urllib.parse.parse_qs(parsed_path.query)
            text = query.get('text', [''])[0]
            target_lang = query.get('lang', ['ja'])[0]
            from_lang = query.get('from', ['ja'])[0]
            
            # 安全装置：翻訳元と翻訳先が同じ場合は通信せずそのまま返す
            if from_lang == target_lang:
                translated_text = text
            else:
                translated_text = translate_text_with_mymemory(text, from_lang=from_lang, target_lang=target_lang)
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Cache-Control', 'no-store')
            super().end_headers()
            
            response_data = json.dumps({'translatedText': translated_text})
            self.wfile.write(response_data.encode('utf-8'))
            return
            
        super().do_GET()

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving at port {PORT}")
    httpd.serve_forever()
