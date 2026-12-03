from http.server import HTTPServer, BaseHTTPRequestHandler

class RobotTestHandler(BaseHTTPRequestHandler):
    # CORS（ブラウザからの別オリジン通信）を許可するためのヘッダー
    def send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")

    # ブラウザの事前確認（プリフライトリクエスト）への応答
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()

    # POSTリクエストを受信したときの処理
    def do_POST(self):
        if self.path == "/run":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8", errors="replace")

            print("\n" + "=" * 40)
            print("【通信受信】POST /run を受け取りました！")
            print("=" * 40)
            print(body)
            print("=" * 40 + "\n")

            # エディタ側へ「200 OK」を返す
            self.send_response(200)
            self.send_cors_headers()
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write("OK".encode("utf-8"))
        else:
            self.send_response(404)
            self.send_cors_headers()
            self.end_headers()

if __name__ == "__main__":
    print(f"テストサーバーを起動しました: http://127.0.0.1:5000/run")
    print("終了するには Ctrl+C を押してください。")
    HTTPServer(("127.0.0.1",5000), RobotTestHandler).serve_forever()