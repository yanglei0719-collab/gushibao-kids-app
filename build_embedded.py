#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把"古诗宝贝"全部朗读内容用 edge-tts 生成为真人语音，直接打包进 HTML（离线可用）。
- 复用 gen_v5 的 POEMS/CHARS/GUOXUE/STORIES/IDIOMS 数据与已生成的 v24 模板。
- 枚举 JS 里所有 speak(text) 调用会用到的精确文本 -> 逐条合成 mp3 -> base64 内嵌。
- 手机拿到这个单文件 HTML，用浏览器打开即可出声，无需服务器/网络。
"""
import os, io, asyncio, json, hashlib, base64, importlib.util, concurrent.futures
import edge_tts

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "tts_cache")
os.makedirs(CACHE, exist_ok=True)
VOICE = "zh-CN-XiaoxiaoNeural"

# ---- 1. 载入数据（同时触发 v24 模板写出）----
spec = importlib.util.spec_from_file_location("gen_v5", os.path.join(BASE, "gen_v5.py"))
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)
POEMS, CHARS, GUOXUE, STORIES, IDIOMS = (gen.POEMS, gen.chars, gen.GUOXUE,
    gen.STORIES, gen.IDIOMS)

# ---- 2. 枚举所有朗读文本（必须与 JS 中 speak(text) 的字符串逐字一致）----
texts = []
def add(t):
    if t and t not in texts:
        texts.append(t)

# 固定语句
add("你好，我是小熊猫，我们一起来学古诗吧！")
add("再看看图～")
add("请看图，找一找是哪个字")
add("真棒，你找对啦！")
add("真棒！你又学会一首诗啦！")
add("你认识这个字啦，真厉害！")
add("故事讲完啦，你听得真认真！")

# 「我不会」鼓励语（必须与 JS cantRecite() 里的字符串逐字一致）
add("没关系，我们再听一遍，要努力啊！")
add("别着急，多听几遍就会啦，要努力啊！")
add("不会没关系的，我们再来一次，加油！")
add("小熊猫陪你再听一遍，你一定行！")

# 古诗逐句
for p in POEMS:
    for ln in p["lines"]:
        add(ln["t"])

# 识字：看，这是{emoji}，{ch}，{py}{，word}
for c in CHARS:
    s = "看，这是" + (c.get("emoji") or "") + "，" + c["ch"] + "，" + c["py"]
    if c.get("word"):
        s += "，" + c["word"]
    add(s)

# 国学
for g in GUOXUE.values():
    if g.get("type") == "jieqi":
        for it in g["items"]:
            add(it["name"] + "：" + it["desc"])
    else:
        for seg in g["segments"]:
            add(seg["t"])
# 二十四节气歌 4 句（与 JS 中数组一致）
for s in ["春雨惊春清谷天，", "夏满芒夏暑相连。", "秋处露秋寒霜降，", "冬雪雪冬小大寒。"]:
    add(s)

# 故事 逐段
for s in STORIES:
    for para in s["paras"]:
        add(para)

# 成语故事：故事分段 + 寓意（寓意朗读带前缀"这个故事告诉我们："，与 JS 一致）
for x in IDIOMS:
    for para in x["paras"]:
        add(para)
    add("这个故事告诉我们：" + x["moral"])
add("成语故事讲完啦，你真棒！")

print("需合成语音条数:", len(texts))

# ---- 3. 并发合成（带磁盘缓存）----
_loop = asyncio.new_event_loop()
asyncio.set_event_loop(_loop)
_sem = asyncio.Semaphore(8)

async def synth_one(text):
    key = hashlib.md5(text.encode("utf-8")).hexdigest()
    path = os.path.join(CACHE, key + ".mp3")
    if os.path.exists(path):
        with open(path, "rb") as f:
            return text, f.read()
    data = None
    for attempt in range(4):
        try:
            async with _sem:
                buf = io.BytesIO()
                comm = edge_tts.Communicate(text, VOICE)
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        buf.write(chunk["data"])
                data = buf.getvalue()
            if data:
                break
        except Exception as e:
            if attempt < 3:
                await asyncio.sleep(1.5 * (attempt + 1))
            else:
                raise
    if not data:
        raise RuntimeError("synth failed: " + text)
    with open(path, "wb") as f:
        f.write(data)
    return text, data

async def synth_all():
    tasks = [synth_one(t) for t in texts]
    return await asyncio.gather(*tasks)

print("正在合成语音（首次较慢，已合成会走缓存）…")
results = _loop.run_until_complete(synth_all())
EMBED = {}
for text, data in results:
    EMBED[text] = "data:audio/mpeg;base64," + base64.b64encode(data).decode("ascii")
print("合成完成，音频总量: %.1f MB" % (sum(len(v) for v in EMBED.values()) / 1024 / 1024 * 0.75 / 1024))

# ---- 4. 注入 HTML ----
html_path = os.path.join(BASE, "古诗宝贝-yl-20260925-v25.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()
assert "/*__EMBED__*/" in html, "模板未含语音占位符"
html = html.replace("/*__EMBED__*/", json.dumps(EMBED, ensure_ascii=False))
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)
print("已写入:", html_path, " 文件大小: %.1f MB" % (os.path.getsize(html_path) / 1024 / 1024))

# 复制英文文件名副本便于传输
import shutil
shutil.copy(html_path, os.path.join(BASE, "gushibao.html"))
print("已复制 gushibao.html")
