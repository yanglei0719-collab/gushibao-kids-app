# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# 基础字体
style = doc.styles['Normal']
style.font.name = 'Microsoft YaHei'
style.font.size = Pt(10.5)

def h1(t):
    p = doc.add_heading(t, level=1)
    return p

def h2(t):
    return doc.add_heading(t, level=2)

def para(t, bold=False):
    p = doc.add_paragraph()
    r = p.add_run(t)
    r.bold = bold
    return p

def bullet(t):
    doc.add_paragraph(t, style='List Bullet')

def table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Light Grid Accent 1'
    for i, htext in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ''
        run = c.paragraphs[0].add_run(htext)
        run.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = str(val)
    return t

# ===== 封面 =====
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('3-5 岁大屏益智成长平台')
r.bold = True
r.font.size = Pt(22)
sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
rs = sub.add_run('产品设计建议书（综合成长平台 × 大屏TV/投影 × 免费+内容包）')
rs.font.size = Pt(12)
rs.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
meta.add_run('编制日期：2026-09-25 ｜ 版本：v1 ｜ 适用：产品立项评审').font.size = Pt(9)
doc.add_paragraph()

# ===== 1 产品定位 =====
h1('一、产品定位与一句话定义')
para('目标组合（已确认）：综合成长平台 × 大屏 TV / 投影 × 免费+内容包 × 内容资源外部获取。')
para('一句话定义：', bold=True)
para('“客厅里会说话的早教伙伴”——以语音优先交互、家长可控、覆盖六大发展领域的分龄益智内容平台，基础免费、主题内容包付费解锁。')
para('与竞品的差异点：', bold=True)
bullet('大屏天然适合亲子共看、护眼优于手机；但幼儿无法使用遥控器，因此以“语音+家长手机辅控+投影体感”替代遥控器成为主交互。')
bullet('综合成长平台定位：不局限于单科，而是语言/数理/科学/艺术/社会情感/运动精细六领域贯通，配成长档案。')

# ===== 2 大屏交互范式 =====
h1('二、大屏交互范式（核心矛盾与解法）')
para('核心矛盾：3-5 岁幼儿几乎无法操作传统遥控器（方向键+确认+返回对幼儿不友好）。若照搬手机 2×2 大按钮触控范式，TV 端不成立。', bold=True)
para('解法优先级：', bold=True)
bullet('语音优先（主交互）：卡通伙伴用语音下达任务、收集答案，幼儿动口不动手。')
bullet('家长手机辅控：手机 App 当“超级遥控器”，家长替幼儿选择/翻页，电视只负责呈现与反馈。')
bullet('投影体感（可选增强）：若走投影路线，加入简单肢体动作（拍手、举手）触发，契合运动精细领域。')
bullet('遥控器降级方案：仅作兜底，遵循 TV 厂商规范（四向导航+确认+返回+退出）。')
para('依据学术与厂商规范的关键设计原则（来源：Springer 学前儿童交互 TV 研究、Samsung/Tizen TV 设计原则、Internet Matters 家庭 TV 指南）：', bold=True)
table(['原则', '落地要求'],
      [['图标直径 ≥ 64px', '大屏 3 米视距下元素必须足够大，焦点态高对比'],
       ['避免屏幕文字', '用语音+图标传达指令，零文字门槛'],
       ['真实世界隐喻', '用孩子熟悉的物体（水果/动物）做按钮'],
       ['选错只晃动不扣分', '零惩罚、即时正向反馈，护住试错勇气'],
       ['扁平层级', '最多 2 级菜单，每屏都能退出/重复'],
       ['听觉反馈', '每次操作有声音确认，降低盯屏需求'],
       ['成人仅监督', '家长不替代操作，仅做管控与陪伴']])

# ===== 3 内容架构 =====
h1('三、内容架构（六领域 × 年龄分水岭）')
para('内容组织为单位“主题包”，每包由 4-8 个 10-15 分钟关卡组成，匹配 WHO 单次 ≤20 分钟建议。')
table(['领域', '3-4 岁可达', '4-5 岁可达'],
      [['语言沟通', '听指令、说短句、认图卡', '讲小故事、爱问为什么'],
       ['数理逻辑', '配对分类、点数 1-3', '点数 5 内、比多少'],
       ['科学探索', '认颜色形状、认动植物', '简单因果、天气变化'],
       ['艺术创造', '自由涂鸦、跟唱儿歌', '简单手工、辨声音'],
       ['社会情感', '认情绪、学轮流等待', '分享、化解小冲突'],
       ['运动精细', '跑跳平衡、串大珠', '沿线剪、描红涂色']])

# ===== 4 商业模式 =====
h1('四、商业模式与内容包设计')
para('模式：免费下载 + 基础免费 + 主题内容包/会员付费解锁（你已选“免费+内容包”）。', bold=True)
para('定价参考（来自 2026 年早教 APP 实测）：', bold=True)
table(['产品', '免费范围', '付费参考'],
      [['宝宝巴士', '每日限免内容/试听', '会员年费约 298 元'],
       ['洪恩识字', '入门课程', '单科年卡 199-299 元 / 永久包 198 元'],
       ['古古识字', '2700 词条等基础全免费、无广告', '3 年会员约 158 元（买断）']])
para('本产品内容包建议：', bold=True)
bullet('基础免费层：每个领域 1 个“体验包”（如动物认知、颜色形状），无广告、无内购弹窗。')
bullet('主题付费包：单包 30-98 元，如“交通工具包”“古诗启蒙包”“情绪小怪兽包”。')
bullet('成长会员：年费约 298 元解锁全领域 + 成长档案 + 家长报告（参考行业锚定）。')
bullet('严禁：自动续费陷阱、诱导点击、跨包强制捆绑——这类做法会直接损害家长信任。')

# ===== 5 内容资源清单（网上找到） =====
h1('五、内容资源清单（外部获取，已网上核实）')
para('5.1 分发渠道（大屏）：', bold=True)
bullet('当贝市场：2 亿大屏用户，TV/投影/盒子专属应用商店，支持手机远程推送 APK。')
bullet('小米电视“儿童成长平台”：已与洪恩、DK、国家地理少儿版合作，可谈内容接入而非自建商店。')
bullet('品牌自带商店：华为智慧屏、极米/当贝投影、海信、TCL 均有无障碍/TV 应用入口。')
bullet('投屏引流：手机端免费内容 → 投屏到大屏，作为低成本冷启动路径。')
para('5.2 免费可商用素材（CC0 / 商用无需署名）：', bold=True)
bullet('Pixabay：海量卡通插画/矢量/SVG，CC0，商用免署名，首选。')
bullet('Openclipart：全部公有领域 CC0，多为 SVG，可无限缩放改色，适合图标/简图。')
bullet('Public Domain Vectors：公有领域矢量，简洁实用。')
bullet('Vecteezy / Freepik：质量高但免费版需署名，适合非核心装饰元素。')
para('5.3 配音与语音：', bold=True)
bullet('儿童音色 TTS：讯飞、标贝、微软 Azure 中文童声，用于语音引导与反馈。')
bullet('真人配音外包：在配音接单平台（如闪电配音、猪八戒）按集采购，成本可控。')
para('5.4 竞品/案例参考：', bold=True)
bullet('宝宝巴士 TV 版（低龄儿歌+认知）、洪恩（单科深耕）、古古识字（基础全免费+买断）。')

# ===== 6 合规护眼 =====
h1('六、合规、护眼与儿童保护')
bullet('时长管控：单次 ≤20 分钟、每日 ≤1 小时（WHO 建议 2-5 岁），到时语音提醒休息。')
bullet('护眼：低蓝光模式、自适应亮度、无闪烁；画面低饱和、无炫光特效（参考古古识字护眼设计）。')
bullet('无广告、无内购诱导弹窗；家长端统一管控购买与时长。')
bullet('内容适龄：严格按 3-4 / 4-5 分龄，避免超前认知负荷。')

# ===== 7 MVP =====
h1('七、MVP 范围与里程碑')
para('MVP = 1 个领域（建议“科学探索/认知”）× 1 个核心交互范式（语音配对）× 大屏 TV 端。', bold=True)
table(['阶段', '目标', '产出'],
      [['第 1 月', '确定语音交互范式 + 视觉风格', '交互原型、UI 规范、5 个演示关卡'],
       ['第 2 月', '接入 CC0 素材 + 童声 TTS', '可玩 Demo（1 领域 8 关）'],
       ['第 3 月', '当贝/小米渠道上架免费版', '上线 v1.0 + 家长端基础管控'],
       ['第 4 月', '首个付费主题包 + 数据复盘', '内容包 1.0、留存/转化基线']])

# ===== 8 风险 =====
h1('八、主要风险与对策')
table(['风险', '对策'],
      [['幼儿遥控器不可用', '语音优先 + 家长手机辅控，遥控器仅兜底'],
       ['大屏留存低于手机', '强化亲子共看+成长档案，提升家长价值'],
       ['内容包付费转化低', '基础免费做厚、单包低价（30-98）、避免自动续费陷阱'],
       ['素材风格不统一', '确立 1 套视觉规范，CC0 素材统一改色重绘']])

doc.save('3-5岁大屏益智成长平台-设计建议书-yl-20260925-v1.docx')
print('saved')
