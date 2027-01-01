# -*- coding: utf-8 -*-
import json, re
from pypinyin import pinyin, Style

# ===== 500 字常用字表（按类别，去重后截断到 500）=====
groups = [
 ("自然", "日 月 星 光 天 地 风 云 雨 雪 冰 水 火 山 石 田 土 沙 泥 河 海 江 湖 池 泉 林 木 树 叶 花 草 苗 禾 米 谷 麦 瓜 果 桃 李 杏 梨 苹 橘 蕉 萝 卜 菜 藕 莲 荷 竹 松 柏 柳 枫 菊 兰 梅"),
 ("动物", "猫 狗 猪 牛 羊 马 驴 兔 鼠 虎 狮 熊 猴 狐 狼 鹿 象 豹 鸟 鸡 鸭 鹅 鱼 虫 蜂 蝶 燕 雁 雀 龟 蛇 蛙 虾 蟹 蚕 鹤 鸦 鹊 蜻 蜓 蚁 蜘 蛛 螃"),
 ("人物", "人 口 手 足 目 耳 鼻 舌 牙 心 头 发 面 眼 眉 指 掌 身 体 血 汗 爸 妈 哥 姐 弟 妹 儿 孩 男 女 老 幼 师 生 友 我 你 他 她 们 自 己 家 姓 名 爷 奶 叔 姑 舅 姨 婆 公"),
 ("数字", "一 二 三 四 五 六 七 八 九 十 百 千 万 零 半 两 双 第 上 下 左 右 前 后 中 内 外 里 边 东 西 南 北 旁 间 倍 余 整"),
 ("动作", "吃 喝 看 听 说 读 写 画 唱 跳 跑 走 站 坐 飞 游 爬 哭 笑 睡 醒 起 来 去 回 开 关 拿 放 找 玩 学 问 答 帮 给 送 买 卖 种 收 洗 穿 脱 戴 扫 擦 抱 牵 指 打 拍 拉 推 抬 扛 丢 捡 拾 折 剪 贴 涂 抹 舔 含 咬 吞 咽 举 招 摇 摆"),
 ("物品", "门 窗 桌 椅 床 灯 钟 伞 帽 衣 裤 鞋 袜 杯 碗 盘 筷 勺 锅 刀 笔 纸 书 包 球 车 船 机 琴 鼓 笛 镜 表 铃 旗 扇 桶 盆 缸 瓶 罐 篮 筐 绳 线 针 钉 锁 钥 网 梯 桥 路 房 屋 楼 墙 瓦 砖"),
 ("颜色", "红 黄 蓝 绿 白 黑 紫 橙 粉 灰 彩 青"),
 ("形容", "大 小 多 少 长 短 高 矮 胖 瘦 圆 方 尖 平 弯 直 粗 细 远 近 新 旧 快 慢 轻 重 空 满 干 湿 冷 热 暖 凉 甜 苦 酸 咸 香 臭 亮 暗 清 浊 美 丑 好 坏 对 错 真 假 早 晚 春 夏 秋 冬 年 岁 时 刻 分 秒"),
 ("其他", "的 了 是 在 有 和 个 这 那 哪 都 很 也 不 没 又 才 再 更 最 比 把 被 让 向 从 到 过 等 跟 同 为 因 所 以 但 如 果 虽 然 于 之 其 此 或 某 各 每 全 部 总 共 只 仅 恰 刚 正 将 已 曾 须 必 应 该 可 能 会 要 想 愿 喜 爱 怕 知 道 懂 白 识 法 意 思 念 记 忘 觉 得 感 受 发 现 见 闻 尝 试 验 证 显 然 突 居 果 既 究 竟 毕 至 甚 乃 反 倒 宁 何 尚 暂 且 依 仍 旧 照 次 陆 续 纷 渐 逐 连 永 久 持 延 绵 息 止 堪 愧 畏 惧"),
]

# emoji 图卡映射（具体字）
emoji_map = {
 "日":"☀️","月":"🌙","星":"⭐","光":"💡","天":"🌌","地":"🌍","风":"🍃","云":"☁️","雨":"🌧️","雪":"❄️","冰":"🧊","水":"💧","火":"🔥","山":"⛰️","石":"🪨","田":"🌾","土":"🟫","沙":"🏖️","泥":"🟤","河":"🌊","海":"🌊","江":"🌊","湖":"💧","池":"🏊","泉":"⛲","林":"🌲","木":"🌳","树":"🌳","叶":"🍃","花":"🌸","草":"🌿","苗":"🌱","禾":"🌾","米":"🍚","谷":"🌾","麦":"🌾","瓜":"🍉","果":"🍎","桃":"🍑","李":"🍒","杏":"🍑","梨":"🍐","苹":"🍎","橘":"🍊","蕉":"🍌","萝":"🥕","卜":"🥕","菜":"🥬","藕":"🪷","莲":"🪷","荷":"🌸","竹":"🎋","松":"🌲","柏":"🌲","柳":"🌳","枫":"🍁","菊":"🌼","兰":"🌸","梅":"🌸",
 "猫":"🐱","狗":"🐶","猪":"🐷","牛":"🐮","羊":"🐑","马":"🐴","驴":"🐴","兔":"🐰","鼠":"🐭","虎":"🐯","狮":"🦁","熊":"🐻","猴":"🐵","狐":"🦊","狼":"🐺","鹿":"🦌","象":"🐘","豹":"🐆","鸟":"🐦","鸡":"🐔","鸭":"🐤","鹅":"🦢","鱼":"🐟","虫":"🐛","蜂":"🐝","蝶":"🦋","燕":"🐦","雁":"🦢","雀":"🐦","龟":"🐢","蛇":"🐍","蛙":"🐸","虾":"🦐","蟹":"🦀","蚕":"🐛","鹤":"🦩","鸦":"🐦","鹊":"🐦","蜻":"🪰","蜓":"🪰","蚁":"🐜","蜘":"🕷️","蛛":"🕷️","螃":"🦀",
 "人":"🧍","口":"👄","手":"✋","足":"🦶","目":"👀","耳":"👂","鼻":"👃","舌":"👅","牙":"🦷","心":"❤️","头":"🙆","发":"💇","面":"😊","眼":"👁️","眉":"🤨","指":"👆","掌":"🤚","身":"🧍","体":"🧍","血":"🩸","汗":"💦","爸":"👨","妈":"👩","哥":"👦","姐":"👧","弟":"👦","妹":"👧","儿":"👶","孩":"🧒","男":"👦","女":"👧","老":"👴","幼":"👶","师":"👨‍🏫","生":"🧑","友":"🤝","我":"🙋","你":"🙂","他":"🧑","她":"👩","们":"👥","自":"🙇","己":"🙇","家":"🏠","姓":"📛","名":"🏷️","爷":"👴","奶":"👵","叔":"👨","姑":"👩","舅":"👨","姨":"👩","婆":"👵","公":"👴",
 "一":"1️⃣","二":"2️⃣","三":"3️⃣","四":"4️⃣","五":"5️⃣","六":"6️⃣","七":"7️⃣","八":"8️⃣","九":"9️⃣","十":"🔟","百":"💯","千":"🔢","万":"🔢","零":"0️⃣","半":"✂️","两":"2️⃣","双":"👯","第":"🔢","上":"⬆️","下":"⬇️","左":"⬅️","右":"➡️","前":"⬆️","后":"⬇️","中":"🎯","内":"🔵","外":"🔘","里":"📦","边":"➡️","东":"🌅","西":"🌇","南":"🧭","北":"🧭","旁":"↔️","间":"↔️","倍":"✖️","余":"➕","整":"🔢",
 "门":"🚪","窗":"🪟","桌":"🪑","椅":"🪑","床":"🛏️","灯":"💡","钟":"🕰️","伞":"🌂","帽":"🧢","衣":"👕","裤":"👖","鞋":"👟","袜":"🧦","杯":"🥤","碗":"🥣","盘":"🍽️","筷":"🥢","勺":"🥄","锅":"🍲","刀":"🔪","笔":"✏️","纸":"📄","书":"📖","包":"🎒","球":"⚽","车":"🚗","船":"⛵","机":"✈️","琴":"🎹","鼓":"🥁","笛":"🎶","镜":"🪞","表":"⌚","铃":"🔔","旗":"🚩","扇":"🪭","桶":"🪣","盆":"🪣","缸":"🏺","瓶":"🍶","罐":"🥫","篮":"🧺","筐":"🧺","绳":"🪢","线":"🧵","针":"🪡","钉":"📌","锁":"🔒","钥":"🔑","网":"🕸️","梯":"🪜","桥":"🌉","路":"🛣️","房":"🏠","屋":"🏠","楼":"🏢","墙":"🧱","瓦":"🏠","砖":"🧱",
 "红":"🔴","黄":"🟡","蓝":"🔵","绿":"🟢","白":"⚪","黑":"⚫","紫":"🟣","橙":"🟠","粉":"🩷","灰":"🩶","彩":"🌈","青":"🟢",
 "大":"🐘","小":"🐭","多":"💰","少":"🔻","长":"📏","短":"📐","高":"📐","矮":"📐","胖":"🐷","瘦":"🐒","圆":"⚪","方":"⬛","尖":"🔺","平":"➖","弯":"🌙","直":"➡️","粗":"⬛","细":"➖","远":"🔭","近":"📏","新":"🆕","旧":"🕰️","快":"⚡","慢":"🐢","轻":"🍃","重":"🏋️","空":"🕳️","满":"💯","干":"🍂","湿":"💧","冷":"🥶","热":"🥵","暖":"🔥","凉":"❄️","甜":"🍬","苦":"🤢","酸":"🍋","咸":"🧂","香":"🌸","臭":"💩","亮":"💡","暗":"🌑","清":"💧","浊":"💧","美":"💐","丑":"🤢","好":"👍","坏":"👎","对":"✅","错":"❌","真":"✅","假":"🎭","早":"🌅","晚":"🌙","春":"🌸","夏":"☀️","秋":"🍂","冬":"❄️","年":"📅","岁":"🎂","时":"⏰","刻":"⏱️","分":"⏲️","秒":"⏱️",
}

# 组词映射（具体字优先）
word_map = {
 "日":"日出","月":"月亮","星":"星星","光":"光亮","天":"天空","地":"大地","风":"大风","云":"白云","雨":"下雨","雪":"雪花","冰":"冰水","水":"喝水","火":"火苗","山":"高山","石":"石头","田":"田地","土":"土地","沙":"沙子","泥":"泥巴","河":"小河","海":"大海","江":"长江","湖":"湖水","池":"水池","泉":"泉水","林":"树林","木":"树木","树":"大树","叶":"叶子","花":"花朵","草":"小草","苗":"禾苗","禾":"禾苗","米":"米饭","谷":"谷子","麦":"麦子","瓜":"西瓜","果":"水果","桃":"桃子","李":"李子","杏":"杏子","梨":"梨子","苹":"苹果","橘":"橘子","蕉":"香蕉","萝":"萝卜","卜":"萝卜","菜":"青菜","藕":"莲藕","莲":"莲花","荷":"荷花","竹":"竹子","松":"松树","柏":"柏树","柳":"柳树","枫":"枫叶","菊":"菊花","兰":"兰花","梅":"梅花",
 "猫":"小猫","狗":"小狗","猪":"小猪","牛":"水牛","羊":"山羊","马":"小马","驴":"毛驴","兔":"兔子","鼠":"老鼠","虎":"老虎","狮":"狮子","熊":"熊猫","猴":"猴子","狐":"狐狸","狼":"狼狗","鹿":"小鹿","象":"大象","豹":"豹子","鸟":"小鸟","鸡":"小鸡","鸭":"小鸭","鹅":"白鹅","鱼":"小鱼","虫":"虫子","蜂":"蜜蜂","蝶":"蝴蝶","燕":"燕子","雁":"大雁","雀":"麻雀","龟":"乌龟","蛇":"小蛇","蛙":"青蛙","虾":"小虾","蟹":"螃蟹","蚕":"蚕宝","鹤":"仙鹤","鸦":"乌鸦","鹊":"喜鹊",
 "人":"人们","口":"人口","手":"小手","足":"手足","目":"目光","耳":"耳朵","鼻":"鼻子","舌":"舌头","牙":"牙齿","心":"爱心","头":"头发","发":"头发","面":"面子","眼":"眼睛","眉":"眉毛","指":"手指","掌":"手掌","身":"身体","体":"身体","血":"鲜血","汗":"汗水","爸":"爸爸","妈":"妈妈","哥":"哥哥","姐":"姐姐","弟":"弟弟","妹":"妹妹","儿":"儿子","孩":"孩子","男":"男孩","女":"女孩","老":"老人","幼":"幼小","师":"老师","生":"学生","友":"朋友","我":"我们","你":"你们","他":"他们","她":"她们","们":"我们","自":"自己","己":"自己","家":"家人","姓":"姓名","名":"名字","爷":"爷爷","奶":"奶奶","叔":"叔叔","姑":"姑姑","舅":"舅舅","姨":"阿姨","婆":"婆婆","公":"公公",
 "一":"一个","二":"二个","三":"三个","四":"四个","五":"五个","六":"六个","七":"七个","八":"八个","九":"九个","十":"十个","百":"一百","千":"一千","万":"一万","零":"零个","半":"一半","两":"两个","双":"一双","第":"第一","上":"上面","下":"下面","左":"左边","右":"右边","前":"前面","后":"后面","中":"中间","内":"里面","外":"外面","里":"里面","边":"旁边","东":"东方","西":"西方","南":"南方","北":"北方","旁":"旁边","间":"中间","倍":"加倍","余":"多余","整":"整齐",
 "门":"大门","窗":"窗户","桌":"桌子","椅":"椅子","床":"床铺","灯":"台灯","钟":"时钟","伞":"雨伞","帽":"帽子","衣":"衣服","裤":"裤子","鞋":"鞋子","袜":"袜子","杯":"水杯","碗":"碗筷","盘":"盘子","筷":"筷子","勺":"勺子","锅":"锅盖","刀":"小刀","笔":"铅笔","纸":"白纸","书":"书本","包":"书包","球":"皮球","车":"汽车","船":"小船","机":"飞机","琴":"钢琴","鼓":"小鼓","笛":"笛子","镜":"镜子","表":"手表","铃":"铃铛","旗":"国旗","扇":"扇子","桶":"水桶","盆":"脸盆","缸":"水缸","瓶":"花瓶","罐":"罐头","篮":"篮子","筐":"竹筐","绳":"绳子","线":"线条","针":"针线","钉":"钉子","锁":"锁头","钥":"钥匙","网":"渔网","梯":"梯子","桥":"小桥","路":"马路","房":"房子","屋":"屋子","楼":"楼房","墙":"墙壁","瓦":"瓦片","砖":"砖头",
 "红":"红色","黄":"黄色","蓝":"蓝色","绿":"绿色","白":"白色","黑":"黑色","紫":"紫色","橙":"橙色","粉":"粉色","灰":"灰色","彩":"彩色","青":"青色",
 "大":"大象","小":"小猫","多":"多少","少":"多少","长":"长短","短":"短小","高":"高山","矮":"矮个","胖":"胖乎","瘦":"瘦小","圆":"圆球","方":"方块","尖":"尖角","平":"平地","弯":"弯月","直":"直尺","粗":"粗壮","细":"细小","远":"远方","近":"近处","新":"新年","旧":"旧衣","快":"快乐","慢":"慢慢","轻":"轻轻","重":"重要","空":"天空","满":"满意","干":"干净","湿":"湿润","冷":"冷水","热":"热水","暖":"温暖","凉":"凉风","甜":"甜瓜","苦":"苦药","酸":"酸梅","咸":"咸菜","香":"香味","臭":"臭味","亮":"亮光","暗":"暗处","清":"清水","浊":"浑浊","美":"美丽","丑":"丑陋","好":"好人","坏":"坏人","对":"对错","错":"错误","真":"真实","假":"假山","早":"早晨","晚":"晚上","春":"春天","夏":"夏天","秋":"秋天","冬":"冬天","年":"过年","岁":"岁数","时":"时间","刻":"时刻","分":"分钟","秒":"秒钟",
 "了":"来了","是":"是的","在":"在家","有":"没有","和":"和好","个":"一个","这":"这里","那":"那里","哪":"哪里","都":"都是","很":"很多","也":"也是","不":"不好","没":"没有","又":"又是","才":"刚才","再":"再见","更":"更好","最":"最好","比":"比较","把":"把手","被":"被动","让":"让开","向":"方向","从":"从来","到":"到了","过":"过去","等":"等人","跟":"跟着","同":"同学","为":"因为","因":"因为","所":"所以","以":"以后","但":"但是","如":"如果","果":"果子","虽":"虽然","然":"然后","于":"于是","之":"之后","其":"其中","此":"此处","或":"或者","某":"某个","各":"各个","每":"每天","全":"全部","部":"部分","总":"总是","共":"共同","只":"只有","仅":"仅仅","恰":"恰当","刚":"刚才","正":"正好","将":"将来","已":"已经","曾":"曾经","须":"必须","必":"必定","应":"应该","该":"应该","可":"可以","能":"能够","会":"学会","要":"要紧","想":"想法","愿":"愿望","喜":"喜欢","爱":"爱好","怕":"害怕","知":"知道","道":"道路","懂":"懂得","白":"白色","识":"认识","法":"办法","意":"意思","思":"思想","念":"想念","记":"记住","忘":"忘记","觉":"觉得","得":"得到","感":"感觉","受":"接受","发":"发现","现":"现在","见":"看见","闻":"新闻","尝":"品尝","试":"尝试","验":"验证","证":"证明","显":"明显","突":"突然","居":"居然","果":"果然","既":"既然","究":"究竟","竟":"竟然","毕":"毕业","至":"至今","甚":"甚至","乃":"乃是","反":"反对","倒":"倒车","宁":"安宁","何":"如何","尚":"高尚","暂":"暂时","且":"而且","依":"依靠","仍":"仍然","旧":"新旧","照":"照顾","次":"次数","陆":"陆续","续":"继续","纷":"纷纷","渐":"渐渐","逐":"逐渐","连":"连长","永":"永远","久":"久远","持":"坚持","延":"延长","绵":"绵羊","息":"休息","止":"停止","堪":"不堪","愧":"惭愧","畏":"畏惧","惧":"惧怕",
}

def get_py(ch):
    try:
        r = pinyin(ch, style=Style.TONE, heteronym=False)
        return r[0][0]
    except Exception:
        return "?"

# 展开、去重、截断
seen = []
seen_set = set()
for cat, s in groups:
    for ch in s.split():
        if ch and ch not in seen_set:
            seen_set.add(ch)
            seen.append((cat, ch))
        if len(seen) >= 500:
            break
    if len(seen) >= 500:
        break

chars = []
for cat, ch in seen:
    chars.append({
        "ch": ch,
        "py": get_py(ch),
        "emoji": emoji_map.get(ch, "🔤"),
        "word": word_map.get(ch, ""),
        "cat": cat,
    })

print("总字数:", len(chars), " 类别:", {c: sum(1 for x in chars if x['cat']==c) for c in set(x['cat'] for x in chars)})

# ===== HTML 模板 =====
HTML = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<title>古诗宝贝 · 3-5岁古诗词与看图识字（500字）</title>
<style>
  :root{
    --bg:#FCF8F0; --card:#FFFFFF; --ink:#3A3A3A; --muted:#8A8678;
    --blue:#5BA3E0; --green:#7BC47F; --amber:#F4B860; --pink:#F0909B;
    --line:#ECE4D6; --radius:24px;
  }
  *{box-sizing:border-box; -webkit-tap-highlight-color:transparent;}
  html,body{margin:0; padding:0; height:100%;}
  body{font-family:"Microsoft YaHei","PingFang SC",sans-serif; background:var(--bg); color:var(--ink);
    display:flex; justify-content:center; align-items:flex-start; min-height:100%;}
  #app{width:100%; max-width:900px; padding:20px 16px 40px;}
  .topbar{display:flex; align-items:center; justify-content:space-between; margin-bottom:14px;}
  .brand{display:flex; align-items:center; gap:10px; font-size:20px; font-weight:700;}
  .brand .mascot{font-size:30px;}
  .parent-btn{border:2px solid var(--line); background:var(--card); color:var(--muted);
    border-radius:999px; padding:8px 16px; font-size:14px; cursor:pointer;}
  .screen{display:none;}
  .screen.active{display:block; animation:fade .3s ease;}
  @keyframes fade{from{opacity:0; transform:translateY(8px);} to{opacity:1; transform:none;}}
  .tabs{display:flex; gap:12px; margin:0 4px 12px;}
  .tab{flex:1; border:2px solid var(--line); background:var(--card); color:var(--muted);
    border-radius:999px; padding:12px; font-size:16px; font-weight:700; cursor:pointer; text-align:center;}
  .tab.active{background:var(--blue); color:#fff; border-color:var(--blue);}
  .grid{display:grid; grid-template-columns:repeat(3,1fr); gap:12px;}
  @media(min-width:560px){.grid{grid-template-columns:repeat(5,1fr);}}
  @media(min-width:820px){.grid{grid-template-columns:repeat(8,1fr);}}

  .poem-card{background:var(--card); border:2px solid var(--line); border-radius:var(--radius);
    padding:14px 8px; text-align:center; cursor:pointer; min-height:120px;
    display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px;
    transition:transform .12s ease;}
  .poem-card:active{transform:scale(.97);}
  .poem-card .emoji{font-size:38px;}
  .poem-card .title{font-size:15px; font-weight:700;}
  .poem-card .author{font-size:11px; color:var(--muted);}

  .char-card{background:var(--card); border:2px solid var(--line); border-radius:18px;
    padding:10px 4px; text-align:center; cursor:pointer;
    display:flex; flex-direction:column; align-items:center; justify-content:center; gap:4px;
    transition:transform .12s ease;}
  .char-card:active{transform:scale(.95);}
  .char-card .pic{width:46px; height:46px; border-radius:50%; background:#FFF3D6;
    display:flex; align-items:center; justify-content:center; font-size:26px;}
  .char-card .big{font-size:26px; font-weight:800; color:var(--blue); line-height:1;}
  .char-card .py{font-size:10px; color:var(--muted);}

  #charTools{margin:0 4px 12px;}
  .search{width:100%; border:2px solid var(--line); border-radius:999px; padding:12px 16px;
    font-size:15px; outline:none; margin-bottom:10px;}
  .chips{display:flex; flex-wrap:wrap; gap:8px;}
  .chip{border:2px solid var(--line); background:var(--card); color:var(--muted);
    border-radius:999px; padding:7px 13px; font-size:13px; cursor:pointer;}
  .chip.active{background:var(--green); color:#fff; border-color:var(--green);}

  .reader-card{background:var(--card); border:2px solid var(--line); border-radius:var(--radius);
    padding:26px 20px; text-align:center; margin-bottom:18px;}
  .reader-head{display:flex; align-items:center; justify-content:center; gap:10px; margin-bottom:18px;}
  .reader-head .title{font-size:22px; font-weight:800;}
  .reader-head .author{font-size:13px; color:var(--muted);}
  .line{font-size:28px; font-weight:700; line-height:1.5; margin:10px 0; padding:10px 14px;
    border-radius:16px; transition:background .25s ease, color .25s ease; color:#C9C2B4; cursor:pointer;}
  .line .py{display:block; font-size:13px; font-weight:400; color:#B9B2A3; margin-top:2px;}
  .line.on{background:#FFF3D6; color:#2E2A22;}
  .line.on .py{color:#C79A3E;}
  .line.mask{color:transparent;}
  .line.mask .py{visibility:hidden;}

  .char-show{margin:8px 0 4px; display:flex; flex-direction:column; align-items:center; gap:8px;}
  .char-show .ce{width:150px; height:150px; border-radius:28px; background:#FFF3D6;
    display:flex; align-items:center; justify-content:center; font-size:88px; box-shadow:0 6px 0 #F0E2C2;}
  .char-show .c{font-size:64px; font-weight:800; color:var(--blue); line-height:1;}
  .char-show .cp{font-size:18px; color:var(--muted);}
  .char-show .cw{font-size:16px; color:var(--ink);}

  .controls{display:flex; flex-wrap:wrap; gap:12px; justify-content:center; margin-top:8px;}
  .btn{border:none; border-radius:999px; padding:16px 22px; font-size:17px; font-weight:700;
    cursor:pointer; color:#fff; min-width:120px; min-height:60px;
    display:flex; align-items:center; justify-content:center; gap:8px;}
  .btn:active{transform:scale(.97);}
  .btn.blue{background:var(--blue);}
  .btn.green{background:var(--green);}
  .btn.amber{background:var(--amber);}
  .btn.ghost{background:var(--card); color:var(--muted); border:2px solid var(--line);}
  .toggle-row{display:flex; align-items:center; justify-content:center; gap:10px; margin-top:16px; font-size:14px; color:var(--muted);}

  .quiz-box{margin-top:18px; display:none;}
  .quiz-box.show{display:block;}
  .quiz-prompt{font-size:18px; color:var(--ink); margin-bottom:12px;}
  .quiz-pic{width:140px; height:140px; border-radius:26px; background:#FFF3D6; margin:0 auto 16px;
    display:flex; align-items:center; justify-content:center; font-size:80px; box-shadow:0 6px 0 #F0E2C2;}
  .quiz-opts{display:grid; grid-template-columns:repeat(3,1fr); gap:14px;}
  .qopt{border:2px solid var(--line); background:var(--card); border-radius:18px; padding:18px 0;
    font-size:48px; font-weight:800; color:var(--blue); cursor:pointer; min-height:90px;
    display:flex; align-items:center; justify-content:center;}
  .qopt:active{transform:scale(.96);}
  .qopt.right{background:#EAF6EC; border-color:#7BC47F; color:#3F7A45;}
  .qopt.wrong{background:#FBEAEA; border-color:#F0909B; color:#C0504D; animation:shake .4s;}
  @keyframes shake{0%,100%{transform:translateX(0);}25%{transform:translateX(-8px);}75%{transform:translateX(8px);}}

  .reward{display:flex; gap:8px; justify-content:center; margin-top:14px; font-size:26px; min-height:32px;}
  .star-pop{animation:pop .4s ease;}
  @keyframes pop{0%{transform:scale(0);}70%{transform:scale(1.3);}100%{transform:scale(1);}}
  .back{background:none; border:none; color:var(--muted); font-size:15px; cursor:pointer; margin-bottom:10px;}

  .overlay{position:fixed; inset:0; background:rgba(40,36,30,.5); display:none; align-items:center; justify-content:center; padding:20px; z-index:50;}
  .overlay.active{display:flex;}
  .modal{background:var(--card); border-radius:var(--radius); padding:24px; width:100%; max-width:420px;}
  .modal h3{margin:0 0 14px; font-size:18px;}
  .stat{display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid var(--line); font-size:15px;}
  .stat b{font-size:18px; color:var(--blue);}
  .modal .btn{width:100%; margin-top:14px;}
  .hint{font-size:12px; color:var(--muted); margin-top:10px; line-height:1.6;}
  .eyecare{background:#EAF6EC; border:2px solid #CDE9CF; color:#3F7A45; border-radius:16px; padding:12px 14px; font-size:13px; margin-top:14px; display:none;}
  .eyecare.show{display:block;}
  .count{font-size:13px; color:var(--muted); margin:4px 4px 10px;}
</style>
</head>
<body>
<div id="app">
  <div class="topbar">
    <div class="brand"><span class="mascot">🐼</span> 古诗宝贝</div>
    <button class="parent-btn" onclick="openParent()">👨‍👩‍👧 家长</button>
  </div>

  <section id="home" class="screen active">
    <div class="tabs">
      <div class="tab active" id="tabPoem" onclick="setCat('poem')">📜 古诗</div>
      <div class="tab" id="tabChar" onclick="setCat('char')">🔤 看图识字</div>
    </div>
    <div id="charTools" style="display:none">
      <input class="search" id="charSearch" placeholder="🔍 搜汉字或拼音，如：火 / huo" oninput="buildGrid()">
      <div class="chips" id="catChips"></div>
    </div>
    <div class="count" id="gridCount"></div>
    <div class="grid" id="poemGrid"></div>
  </section>

  <section id="reader" class="screen">
    <button class="back" onclick="goHome()">‹ 返回</button>
    <div class="reader-card">
      <div class="reader-head"><span class="mascot">🐼</span>
        <div><div class="title" id="rTitle"></div><div class="author" id="rAuthor"></div></div></div>
      <div id="lines"></div>
      <div class="reward" id="reward"></div>
    </div>
    <div class="controls">
      <button class="btn blue" onclick="playAll()">🔊 听一听</button>
      <button class="btn green" onclick="awardStar()">⭐ 我会背</button>
      <button class="btn amber" id="micBtn" onclick="recite()">🎤 我来说</button>
    </div>
    <div class="toggle-row"><label><input type="checkbox" id="maskToggle" onchange="applyMask()"> 背诵模式（盖住诗句考一考）</label></div>
  </section>

  <section id="char" class="screen">
    <button class="back" onclick="goHome()">‹ 返回</button>
    <div class="reader-card">
      <div class="reader-head"><span class="mascot">🐼</span>
        <div><div class="title" id="cTitle">看图识字</div><div class="author" id="cAuthor"></div></div></div>
      <div class="char-show" id="charShow"></div>
      <div class="reward" id="rewardC"></div>
    </div>
    <div class="controls">
      <button class="btn blue" onclick="readChar()">🔊 听一听</button>
      <button class="btn amber" onclick="startQuiz()">🎯 看图找字</button>
      <button class="btn green" onclick="awardStar()">⭐ 我认识</button>
    </div>
    <div class="quiz-box" id="quizBox">
      <div class="quiz-prompt" id="quizPrompt"></div>
      <div class="quiz-pic" id="quizPic"></div>
      <div class="quiz-opts" id="quizOpts"></div>
    </div>
  </section>
</div>

<div class="overlay" id="parentModal">
  <div class="modal">
    <h3>👨‍👩‍👧 家长中心</h3>
    <div class="stat"><span>今日学习时长</span><b id="pTime">0 分钟</b></div>
    <div class="stat"><span>获得的星星</span><b id="pStars">0 ⭐</b></div>
    <div class="stat"><span>已学古诗 / 识字</span><b id="pLearned">0 / 0</b></div>
    <div class="eyecare" id="eyeCare">👀 护眼提醒：已经看了 15 分钟啦，一起休息一下、看看远处吧！</div>
    <button class="btn ghost" onclick="resetSession()">🔄 清零本次记录</button>
    <button class="btn blue" onclick="closeParent()">完成</button>
    <p class="hint">设计要点：单次 ≤20 分钟、每日 ≤1 小时（WHO 建议 2-5 岁）；无广告、无内购弹窗；家长仅做陪伴与管控。语音由浏览器朗读，建议在安静环境使用。</p>
  </div>
</div>

<script>
const POEMS = [
  {id:1, title:"咏鹅", author:"〔唐〕骆宾王", emoji:"🦢",
   lines:[{t:"鹅鹅鹅，",p:"é é é ，"},{t:"曲项向天歌。",p:"qū xiàng xiàng tiān gē"},{t:"白毛浮绿水，",p:"bái máo fú lǜ shuǐ"},{t:"红掌拨清波。",p:"hóng zhǎng bō qīng bō"}]},
  {id:2, title:"静夜思", author:"〔唐〕李白", emoji:"🌙",
   lines:[{t:"床前明月光，",p:"chuáng qián míng yuè guāng"},{t:"疑是地上霜。",p:"yí shì dì shàng shuāng"},{t:"举头望明月，",p:"jǔ tóu wàng míng yuè"},{t:"低头思故乡。",p:"dī tóu sī gù xiāng"}]},
  {id:3, title:"春晓", author:"〔唐〕孟浩然", emoji:"🌸",
   lines:[{t:"春眠不觉晓，",p:"chūn mián bù jué xiǎo"},{t:"处处闻啼鸟。",p:"chù chù wén tí niǎo"},{t:"夜来风雨声，",p:"yè lái fēng yǔ shēng"},{t:"花落知多少。",p:"huā luò zhī duō shǎo"}]},
  {id:4, title:"悯农", author:"〔唐〕李绅", emoji:"🌾",
   lines:[{t:"锄禾日当午，",p:"chú hé rì dāng wǔ"},{t:"汗滴禾下土。",p:"hàn dī hé xià tǔ"},{t:"谁知盘中餐，",p:"shéi zhī pán zhōng cān"},{t:"粒粒皆辛苦。",p:"lì lì jiē xīn kǔ"}]},
  {id:5, title:"登鹳雀楼", author:"〔唐〕王之涣", emoji:"🏯",
   lines:[{t:"白日依山尽，",p:"bái rì yī shān jìn"},{t:"黄河入海流。",p:"huáng hé rù hǎi liú"},{t:"欲穷千里目，",p:"yù qióng qiān lǐ mù"},{t:"更上一层楼。",p:"gèng shàng yī céng lóu"}]},
  {id:6, title:"风", author:"〔唐〕李峤", emoji:"🍃",
   lines:[{t:"解落三秋叶，",p:"jiě luò sān qiū yè"},{t:"能开二月花。",p:"néng kāi èr yuè huā"},{t:"过江千尺浪，",p:"guò jiāng qiān chǐ làng"},{t:"入竹万竿斜。",p:"rù zhú wàn gān xié"}]},
  {id:7, title:"鹿柴", author:"〔唐〕王维", emoji:"🌲",
   lines:[{t:"空山不见人，",p:"kōng shān bù jiàn rén"},{t:"但闻人语响。",p:"dàn wén rén yǔ xiǎng"},{t:"返景入深林，",p:"fǎn jǐng rù shēn lín"},{t:"复照青苔上。",p:"fù zhào qīng tái shàng"}]},
  {id:8, title:"江雪", author:"〔唐〕柳宗元", emoji:"❄️",
   lines:[{t:"千山鸟飞绝，",p:"qiān shān niǎo fēi jué"},{t:"万径人踪灭。",p:"wàn jìng rén zōng miè"},{t:"孤舟蓑笠翁，",p:"gū zhōu suō lì wēng"},{t:"独钓寒江雪。",p:"dú diào hán jiāng xuě"}]},
  {id:9, title:"池上", author:"〔唐〕白居易", emoji:"🪷",
   lines:[{t:"小娃撑小艇，",p:"xiǎo wá chēng xiǎo tǐng"},{t:"偷采白莲回。",p:"tōu cǎi bái lián huí"},{t:"不解藏踪迹，",p:"bù jiě cáng zōng jì"},{t:"浮萍一道开。",p:"fú píng yī dào kāi"}]},
  {id:10, title:"所见", author:"〔唐〕袁枚", emoji:"🐂",
   lines:[{t:"牧童骑黄牛，",p:"mù tóng qí huáng niú"},{t:"歌声振林樾。",p:"gē shēng zhèn lín yuè"},{t:"意欲捕鸣蝉，",p:"yì yù bǔ míng chán"},{t:"忽然闭口立。",p:"hū rán bì kǒu lì"}]},
  {id:11, title:"相思", author:"〔唐〕王维", emoji:"🫘",
   lines:[{t:"红豆生南国，",p:"hóng dòu shēng nán guó"},{t:"春来发几枝。",p:"chūn lái fā jǐ zhī"},{t:"愿君多采撷，",p:"yuàn jūn duō cǎi xié"},{t:"此物最相思。",p:"cǐ wù zuì xiāng sī"}]},
  {id:12, title:"古朗月行", author:"〔唐〕李白（节选）", emoji:"🌝",
   lines:[{t:"小时不识月，",p:"xiǎo shí bù shí yuè"},{t:"呼作白玉盘。",p:"hū zuò bái yù pán"},{t:"又疑瑶台镜，",p:"yòu yí yáo tái jìng"},{t:"飞在青云端。",p:"fēi zài qīng yún duān"}]}
];

const CHARS = /*CHARS*/;

let current=null, currentChar=null, stars=0;
let learnedPoem=new Set(), learnedChar=new Set();
let seconds=0, timer=null, cat='poem', curCat='全部', curSearch='';

const grid=document.getElementById('poemGrid');
const CATS=['全部','自然','动物','人物','数字','动作','物品','颜色','形容','其他'];
function buildChips(){
  const box=document.getElementById('catChips'); box.innerHTML='';
  CATS.forEach(c=>{ const d=document.createElement('div'); d.className='chip'+(c===curCat?' active':'');
    d.textContent=c; d.onclick=()=>{ curCat=c; buildChips(); buildGrid(); }; box.appendChild(d); });
}
function buildGrid(){
  grid.innerHTML='';
  if(cat==='poem'){
    POEMS.forEach(poem=>{ const c=document.createElement('div'); c.className='poem-card';
      c.innerHTML=`<div class="emoji">${poem.emoji}</div><div class="title">${poem.title}</div><div class="author">${poem.author}</div>`;
      c.onclick=()=>openReader(poem); grid.appendChild(c); });
    document.getElementById('gridCount').textContent='共 '+POEMS.length+' 首古诗';
  } else {
    const q=curSearch.trim().toLowerCase();
    const list=CHARS.filter(ch=> (curCat==='全部'||ch.cat===curCat) &&
      (q==='' || ch.ch.includes(q) || ch.py.toLowerCase().includes(q)));
    list.forEach(ch=>{ const c=document.createElement('div'); c.className='char-card';
      c.innerHTML=`<div class="pic">${ch.emoji}</div><div class="big">${ch.ch}</div><div class="py">${ch.py}</div>`;
      c.onclick=()=>openChar(ch); grid.appendChild(c); });
    document.getElementById('gridCount').textContent='共 '+list.length+' 个字';
  }
}
function setCat(c){ cat=c; curCat='全部'; document.getElementById('charSearch').value='';
  document.getElementById('tabPoem').classList.toggle('active',c==='poem');
  document.getElementById('tabChar').classList.toggle('active',c==='char');
  document.getElementById('charTools').style.display=(c==='char'?'block':'none');
  buildGrid(); }

let zhVoice=null, audioUnlocked=false;
function pickVoice(){ const vs=speechSynthesis.getVoices();
  zhVoice=vs.find(v=>/zh|Chinese|中文|普通话/i.test(v.lang+v.name))||null; }
if('speechSynthesis' in window){
  pickVoice();
  speechSynthesis.onvoiceschanged=()=>{ pickVoice(); };
}
// 移动端（iOS Safari 等）语音引擎需经用户手势"解锁"，否则首句无声
function unlockAudio(){
  if(audioUnlocked) return; audioUnlocked=true;
  try{ const u=new SpeechSynthesisUtterance(''); u.volume=0; speechSynthesis.speak(u); }catch(e){}
}
document.addEventListener('click', unlockAudio);
document.addEventListener('touchstart', unlockAudio, {passive:true});
function speak(text,onend){
  if(!('speechSynthesis' in window)){ if(onend) setTimeout(onend,400); return; }
  try{ speechSynthesis.resume(); }catch(e){}
  speechSynthesis.cancel();
  const u=new SpeechSynthesisUtterance(text); u.lang='zh-CN'; u.rate=0.8; u.pitch=1.1;
  if(zhVoice) u.voice=zhVoice;
  u.onend=()=>{ if(onend) onend(); };
  u.onerror=()=>{ if(onend) onend(); };
  speechSynthesis.speak(u);
}

function openReader(poem){
  current=poem; document.getElementById('rTitle').textContent=poem.title;
  document.getElementById('rAuthor').textContent=poem.author;
  const box=document.getElementById('lines'); box.innerHTML='';
  poem.lines.forEach(ln=>{ const d=document.createElement('div'); d.className='line';
    d.innerHTML=`${ln.t}<span class="py">${ln.p}</span>`; d.onclick=()=>speak(ln.t); box.appendChild(d); });
  document.getElementById('reward').innerHTML='';
  document.getElementById('maskToggle').checked=false; applyMask();
  show('reader');
}
function playAll(){ if(!current) return; const els=[...document.querySelectorAll('#lines .line')]; let i=0;
  const step=()=>{ if(i>=els.length) return; els.forEach(e=>e.classList.remove('on'));
    els[i].classList.add('on'); speak(current.lines[i].t, ()=>{ i++; setTimeout(step,500); }); }; step(); }
function applyMask(){ const on=document.getElementById('maskToggle').checked;
  document.querySelectorAll('#lines .line').forEach(e=>e.classList.toggle('mask',on)); }

function openChar(ch){
  currentChar=ch; document.getElementById('cAuthor').textContent=ch.py;
  const s=document.getElementById('charShow');
  const w = ch.word ? `<div class="cw">${ch.word}</div>` : '';
  s.innerHTML=`<div class="ce">${ch.emoji}</div><div class="c">${ch.ch}</div><div class="cp">${ch.py}</div>${w}`;
  document.getElementById('rewardC').innerHTML='';
  document.getElementById('quizBox').classList.remove('show');
  show('char');
}
function readChar(){ if(!currentChar) return;
  speak(`看，这是${currentChar.emoji}，${currentChar.ch}，${currentChar.py}${currentChar.word?('，'+currentChar.word):''}`); }
function startQuiz(){
  if(!currentChar) return;
  const ans=CHARS[Math.floor(Math.random()*CHARS.length)];
  const opts=[ans];
  while(opts.length<3){ const c=CHARS[Math.floor(Math.random()*CHARS.length)]; if(!opts.includes(c)) opts.push(c); }
  for(let i=opts.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [opts[i],opts[j]]=[opts[j],opts[i]]; }
  document.getElementById('quizPrompt').textContent='小熊猫说：这张图是哪个字呀？';
  document.getElementById('quizPic').textContent=ans.emoji;
  const box=document.getElementById('quizOpts'); box.innerHTML='';
  opts.forEach(o=>{ const b=document.createElement('div'); b.className='qopt'; b.textContent=o.ch;
    b.onclick=()=>{ if(o===ans){ b.classList.add('right'); speak('真棒，是「'+ans.ch+'」！'); awardStar();
        setTimeout(()=>document.getElementById('quizBox').classList.remove('show'),900); }
      else { b.classList.add('wrong'); speak('再看看图～'); } }; box.appendChild(b); });
  document.getElementById('quizBox').classList.add('show');
  speak('请看图，找一找是哪个字');
}
function awardStar(){ stars++; if(current) learnedPoem.add(current.id); if(currentChar) learnedChar.add(currentChar.ch);
  const r=document.getElementById(currentChar?'rewardC':'reward');
  const s=document.createElement('span'); s.textContent='⭐'; s.className='star-pop'; r.appendChild(s);
  if(!currentChar) speak('真棒！你又学会一首诗啦！'); else speak('你认识这个字啦，真厉害！'); updateParent(); }

const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
function recite(){ if(!SR){ awardStar(); return; }
  const btn=document.getElementById('micBtn'); btn.textContent='🎤 在听…';
  const rec=new SR(); rec.lang='zh-CN'; rec.interimResults=false; rec.maxAlternatives=1; let done=false;
  rec.onresult=()=>{ done=true; btn.textContent='🎤 我来说'; awardStar(); };
  rec.onerror=()=>{ done=true; btn.textContent='🎤 我来说'; awardStar(); };
  rec.onend=()=>{ if(!done){ btn.textContent='🎤 我来说'; awardStar(); } };
  try{ rec.start(); }catch(_){ btn.textContent='🎤 我来说'; awardStar(); }
}
function show(id){ document.querySelectorAll('.screen').forEach(s=>s.classList.remove('active'));
  document.getElementById(id).classList.add('active'); }
function goHome(){ show('home'); }
function openParent(){ updateParent(); document.getElementById('parentModal').classList.add('active');
  if(!timer) timer=setInterval(tick,1000); }
function closeParent(){ document.getElementById('parentModal').classList.remove('active'); }
function tick(){ seconds++; if(seconds===15*60) document.getElementById('eyeCare').classList.add('show'); updateParent(); }
function updateParent(){
  document.getElementById('pTime').textContent=Math.floor(seconds/60)+' 分钟';
  document.getElementById('pStars').textContent=stars+' ⭐';
  document.getElementById('pLearned').textContent=learnedPoem.size+' / '+learnedChar.size;
}
function resetSession(){ stars=0; seconds=0; learnedPoem.clear(); learnedChar.clear();
  document.getElementById('eyeCare').classList.remove('show'); updateParent(); }

buildChips(); buildGrid();
</script>
</body>
</html>'''

chars_js = json.dumps(chars, ensure_ascii=False)
HTML = HTML.replace("/*CHARS*/", chars_js)
with open("古诗宝贝-yl-20260925-v3.html","w",encoding="utf-8") as f:
    f.write(HTML)
print("v3 已生成，字数:", len(chars))
