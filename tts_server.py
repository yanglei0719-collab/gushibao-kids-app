#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""局域网 TTS 代理服务器：手机端语音从此由电脑生成，绕开安卓/荣耀系统缺中文语音的问题。
- 静态文件服务：打开本目录下的 HTML（如 gushibao.html）
- /tts?t=文本  -> 调用 edge-tts 生成中文真人语音 mp3 并返回
音频按文本哈希缓存到 ./tts_cache，避免重复生成。
"""
import os, io, sys, asyncio, hashlib, urllib.parse, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import edge_tts

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(BASE_DIR, "tts_cache")
os.makedirs(CACHE_DIR, exist_ok=True)

VOICE = "zh-CN-XiaoxiaoNeural"  # 微软中文女声，童趣友好
PORT = 8011

# 单线程事件循环，避免多线程重复 new loop 的潜在冲突
_loop = asyncio.new_event_loop()
asyncio.set_event_loop(_loop)

_cache_lock = threading.Lock()

def synth_to_bytes(text: str) -> bytes:
    key = hashlib.md5(text.encode("utf-8")).hexdigest()
    path = os.path.join(CACHE_DIR, key + ".mp3")
    if os.path.exists(path):
        with open(path, "rb") as f:
            return f.read()
    buf = io.BytesIO()
    async def _run():
        comm = edge_tts.Communicate(text, VOICE)
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                buf.write(chunk["data"])
    _loop.run_until_complete(_run())
    data = buf.getvalue()
    with _cache_lock:
        with open(path, "wb") as f:
            f.write(data)
    return data

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=BASE_DIR, **k)

    def do_GET(self):
        if self.path.startswith("/tts"):
            qs = self.path.split("?", 1)[1] if "?" in self.path else ""
            params = urllib.parse.parse_qs(qs)
            text = (params.get("t") or [""])[0]
            if not text:
                self.send_error(400, "missing t")
                return
            try:
                data = synth_to_bytes(text)
            except Exception as e:
                self.send_error(500, "tts error: %s" % e)
                return
            self.send_response(200)
            self.send_header("Content-Type", "audio/mpeg")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "public, max-age=86400")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(data)
            return
        super().do_GET()

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    os.chdir(BASE_DIR)
    httpd = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print("TTS 代理服务器已启动: http://0.0.0.0:%d  (Ctrl+C 停止)" % PORT)
    print("手机请访问: http://<本机局域网IP>:%d/gushibao.html" % PORT)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")
