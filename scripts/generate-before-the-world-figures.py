#!/usr/bin/env python3
"""Rebuild the essay's six editable, dependency-free SVG illustrations.

Facts and limits: docs/research/2026-12-03-before-the-world-recognizes-you.md.
The growth curve is an illustrative recurrence, not empirical human-capital data.
"""

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "static/images/essays/before-the-world-recognizes-you"
INK, MUTED, GRID = "#192a34", "#546570", "#d9e0e4"
BLUE, RUST = "#195f86", "#a64c28"


class Figure:
    def __init__(self, name, height, title, subtitle, description):
        self.name = name
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{height}" viewBox="0 0 640 {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10" fill="none" stroke="#546570" stroke-width="1.5"/></marker></defs>',
            '<style>text{font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;font-variant-numeric:tabular-nums}.en{font-family:Georgia,"Times New Roman",serif}</style>',
            f'<rect width="640" height="{height}" fill="#ffffff"/>',
        ]
        self.text(36, 40, "BEFORE THE GENIUS / RESEARCH FIGURES", 14, MUTED, spacing=1.2)
        self.text(36, 87, title, 30, INK, weight=600)
        self.text(36, 121, subtitle, 19, MUTED)

    def text(self, x, y, value, size=22, fill=INK, anchor="start", weight=400, **extra):
        spacing = f' letter-spacing="{extra["spacing"]}"' if "spacing" in extra else ""
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{spacing}>{escape(str(value))}</text>')

    def line(self, x1, y1, x2, y2, fill=GRID, width=1, dash=None, arrow=False):
        attrs = (f' stroke-dasharray="{dash}"' if dash else "") + (' marker-end="url(#arrow)"' if arrow else "")
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{fill}" stroke-width="{width}"{attrs}/>')

    def rect(self, x, y, width, height, fill, stroke="none"):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill}" stroke="{stroke}"/>')

    def dot(self, x, y, fill, radius=6):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}"/>')

    def save(self):
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / self.name).write_text("\n".join(self.parts + ["</svg>"]) + "\n", encoding="utf-8")


f = Figure("01-parallel-lives.svg", 900, "两位科学家的平行人生", "以年龄为共同尺度 · 年龄为约数", "金出武雄与中村修二以约数年龄对照的成长节点；两人的出生年份、研究领域、组织环境不同。")
for age in range(0, 81, 20):
    x = 60 + age * 6.5
    f.line(x, 170, x, 824)
    f.text(x, 160, age, 19, MUTED, "middle")
f.text(600, 160, "岁", 17, MUTED)
f.rect(36, 180, 568, 40, "#eef5f8")
f.text(48, 208, "金出武雄  /  Takeo Kanade", 24, BLUE, weight=600)
for i, (age, label) in enumerate([(0, "1945 · 出生"), (19, "1964 · 进入京都大学"), (29, "1974 · 博士学位"), (35, "1980 · 赴 CMU"), (71, "2016 · 京都奖")]):
    x, y = 60 + age * 6.5, 252 + i * 46
    f.dot(x, y - 7, BLUE)
    f.text(x + (14 if age < 50 else -14), y, label, 22, INK, "start" if age < 50 else "end")
f.rect(36, 476, 568, 40, "#fbf1eb")
f.text(48, 504, "中村修二  /  Shuji Nakamura", 24, RUST, weight=600)
for i, (age, label) in enumerate([(0, "1954 · 出生"), (25, "1979 · 加入日亚化学"), (34, "1988 · 访问佛罗里达大学"), (39, "1993 · 高亮度蓝光 LED 发布"), (46, "2000 · UCSB 任教"), (60, "2014 · 诺贝尔奖")]):
    x, y = 60 + age * 6.5, 548 + i * 46
    f.dot(x, y - 7, RUST)
    f.text(x + (14 if age < 40 else -14), y, label, 21, INK, "start" if age < 40 else "end")
f.text(36, 862, "来源：京都奖官方履历、诺奖传记、UCSB 简历。", 18, MUTED)
f.save()

f = Figure("02-environmental-leverage.svg", 520, "环境如何放大时间的作用", "固定投入五年，仅比较假设的环境倍数", "假设原有环境为1倍，五年投入折算5个等效研究年；假设新环境为3倍，同样五年折算15个等效研究年。三倍并非实测生产率。")
f.text(36, 181, "原有环境 · 1 倍", 24)
f.rect(36, 202, 176, 46, MUTED)
f.text(230, 234, "5", 30, MUTED, weight=600)
f.text(36, 304, "新环境 · 假设为 3 倍", 24, BLUE)
f.rect(36, 325, 528, 46, BLUE)
f.text(578, 358, "15", 28, BLUE, "start", 600)
f.text(36, 414, "等效研究时间 = 投入年限 × 环境倍数", 22)
f.text(36, 458, "三倍来自金出武雄对当年决策的回忆。", 19, MUTED)
f.text(36, 490, "这是比较用的思想实验，不是科研产出的测量。", 19, MUTED)
f.save()

f = Figure("03-knowledge-to-creation.svg", 740, "从知识积累到创造性研究", "知识与问题可以互为起点", "观察现实或研读理论，界定问题，调用知识，建立方法与工具，实施验证，再形成新知识与新问题。箭头表达分析关系，不是固定研究程序。")
steps = [("观察现实 / 研读理论", "问题也可能来自理论内部"), ("界定值得解决的问题", "明确目标、条件与边界"), ("调用并补充所需知识", "让已有积累参与当前问题"), ("建立方法与工具", "算法、装置、实验或系统"), ("实施、测量与修正", "让结果接受检验"), ("形成新知识与新问题", "成为下一轮研究的起点")]
for i, (title, detail) in enumerate(steps):
    y = 156 + i * 82
    f.rect(88, y, 516, 66, "#eef5f8" if i in [1, 5] else "#f5f7f8")
    f.text(108, y + 29, title, 25, BLUE if i in [1, 5] else INK, weight=600)
    f.text(108, y + 55, detail, 18, MUTED)
    if i < 5:
        f.line(346, y + 67, 346, y + 79, MUTED, 1.7, arrow=True)
f.parts.append('<path d="M88 599H48V189H80" fill="none" stroke="#195f86" stroke-width="2" marker-end="url(#arrow)"/>')
f.text(36, 708, "本文的过程提炼 · 并非所有研究必须遵循的固定步骤", 18, MUTED)
f.save()

f = Figure("04-amateur-expert.svg", 610, "开放的思考，专业的实践", "两种能力的结合 · 概念示意，不是人格测量", "横轴为思考开放性，纵轴为实践专业性。右上角同时具有开放的问题意识和能够实施与验证想法的专业能力。")
f.rect(96, 168, 250, 158, "#f3f5f6")
f.rect(346, 168, 250, 158, "#e8f2f7")
f.rect(96, 326, 250, 158, "#fafafa")
f.rect(346, 326, 250, 158, "#f6f2ee")
f.line(96, 168, 96, 484, MUTED, 1.5)
f.line(96, 484, 596, 484, MUTED, 1.5)
f.line(346, 168, 346, 484, "#ffffff", 2)
f.line(96, 326, 596, 326, "#ffffff", 2)
labels = [(221, 222, "熟练的实践", "可能受惯例限制", INK), (471, 222, "创造性研究", "有想法，也能检验", BLUE), (221, 380, "能力仍待发展", "构想与实施均不足", INK), (471, 380, "大胆的构想", "尚需实施能力", INK)]
for x, y, a, b, c in labels:
    f.text(x, y, a, 26, c, "middle", 600)
    f.text(x, y + 38, b, 20, MUTED, "middle")
f.text(60, 205, "高", 23, MUTED, "middle")
f.text(60, 455, "低", 23, MUTED, "middle")
f.parts.append('<text x="41" y="324" font-family="sans-serif" font-size="20" fill="#546570" text-anchor="middle" transform="rotate(-90 41 324)">实践专业性</text>')
f.text(112, 520, "较低", 21, MUTED)
f.text(580, 520, "较高", 21, MUTED, "end")
f.text(346, 550, "思考开放性 →", 22, MUTED, "middle")
f.text(36, 588, "本文基于金出武雄理念提炼；位置可变，不保证成功。", 18, MUTED)
f.save()

f = Figure("05-compounding-time.svg", 610, "相同投入，不同的再利用假设", "每期新增 1 个抽象单位 · 起点为零 · 不计损耗", "20期后线性积累为20；假设每期再利用效应10%的递推模型为57.3。数值为模型计算，不是人力资本的实证收益率。")
x0, x1, y0, y1 = 76, 566, 454, 166
px = lambda t: x0 + (x1 - x0) * t / 20
py = lambda v: y0 - (y0 - y1) * v / 60
for v in [0, 20, 40, 60]:
    f.line(x0, py(v), x1, py(v))
    f.text(x0 - 12, py(v) + 7, v, 19, MUTED, "end")
for t in [0, 5, 10, 15, 20]:
    f.text(px(t), y0 + 29, t, 19, MUTED, "middle")
f.text(580, 485, "期", 19, MUTED)
f.text(76, 151, "积累（抽象单位）", 18, MUTED)
linear, compounded, c = [], [], 0.0
for t in range(21):
    linear.append((px(t), py(t)))
    compounded.append((px(t), py(c)))
    if t == 20:
        assert abs(c - 57.27499949325606) < 1e-8
    c = 1.1 * c + 1
for values, color, dash in [(linear, MUTED, "7 5"), (compounded, BLUE, None)]:
    points = " ".join(f"{x:.2f},{y:.2f}" for x, y in values)
    f.parts.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"' + (f' stroke-dasharray="{dash}"' if dash else "") + '/>')
f.dot(px(20), py(20), MUTED, 5)
f.dot(px(20), py(57.27499949325606), BLUE, 5)
f.text(554, py(57.27499949325606) - 14, "57.3", 25, BLUE, "end", 600)
f.text(554, py(20) - 15, "20.0", 25, MUTED, "end", 600)
f.line(36, 525, 72, 525, MUTED, 3, dash="7 5")
f.text(82, 532, "线性积累", 21, MUTED)
f.line(280, 525, 316, 525, BLUE, 3)
f.text(326, 532, "假设再利用率 10%", 21, BLUE)
f.text(36, 578, "模型计算：C(t+1) = 1.1 × C(t) + 1。不是收益预测。", 18, MUTED)
f.save()

f = Figure("06-recognition-lag.svg", 490, "突破与最高荣誉的时间差", "蓝光 LED 的实际效用，早于诺贝尔奖的确认", "1993年高亮度蓝色LED发布，2001年日文著作出版，2014年获诺奖。两个间隔约21年和13年，期间已有其他学界、产业与奖项认可。")
px = lambda year: 60 + (year - 1993) / 21 * 520
f.line(60, 250, 580, 250, INK, 2)
for year, label, anchor in [(1993, "蓝光 LED 发布", "start"), (2001, "日文著作出版", "middle"), (2014, "诺贝尔奖", "end")]:
    x = px(year)
    f.dot(x, 250, BLUE if year != 2001 else MUTED, 7)
    f.text(x, 215, year, 29, INK, anchor, 600)
    f.text(x, 317 if year == 2001 else 291, label, 21, INK, anchor)
f.line(60, 169, 580, 169, BLUE, 2)
f.line(60, 169, 60, 180, BLUE, 2)
f.line(580, 169, 580, 180, BLUE, 2)
f.text(320, 159, "约 21 年", 22, BLUE, "middle", 600)
f.line(px(2001), 336, 580, 336, MUTED, 1.5)
f.line(px(2001), 325, px(2001), 336, MUTED, 1.5)
f.line(580, 325, 580, 336, MUTED, 1.5)
f.text((px(2001) + 580) / 2, 368, "约 13 年", 22, MUTED, "middle")
f.text(36, 422, "这是节点间隔，不是“此前无人认可”。", 21, INK)
f.text(36, 458, "来源：诺奖官网传记、获奖公告、日文出版书目。", 18, MUTED)
f.save()

print(f"Generated {len(list(OUT.glob('*.svg')))} SVG figures in {OUT}")
