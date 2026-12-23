import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class RobotTestHandler(BaseHTTPRequestHandler):
    def send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        # カスタムヘッダー（X-File-Name）を許可する
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-File-Name")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()

    def do_POST(self):
        if self.path == "/run":
            content_length = int(self.headers.get("Content-Length", 0))
            # ブラウザから送られたファイル名を取得
            file_name = self.headers.get("X-File-Name", "robot_main.py")
            # 送信されたPythonコードを読み込む
            body = self.rfile.read(content_length).decode("utf-8", errors="replace")

            # --- ここでファイルを保存 ---
            save_path = os.path.join(os.getcwd(), file_name)
            with open(save_path, "w", encoding="utf-8") as f:
                f.write(body)

            print("\n" + "=" * 40)
            print(f"【成功】ファイルを受信し保存しました！")
            print(f"保存先: {save_path}")
            print("=" * 40 + "\n")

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
    print(f"テストサーバーを起動しました: http://0.0.0.0:5000/run")
    print("終了するには Ctrl+C を押してください。")
    HTTPServer(("0.0.0.0", 5000), RobotTestHandler).serve_forever()