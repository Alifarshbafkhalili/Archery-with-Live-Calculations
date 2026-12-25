# -*- coding: utf-8 -*-
"""
=====================================================================
 Archery with Live Calculations
 تیراندازی کمان با محاسبات زنده
 A gamified educational mini-game (Physics, Math, Programming)
 An ATLAS FBG Accelerator Production
 Author: Ali Farshbaf Khalili
 Email:  alifarshbafkhalili@gmail.com
 Version: 0.1.1
 License: MIT (see LICENSE file)
=====================================================================
 REQUIREMENTS:
     Python 3.8+
     Standard library only: turtle, random, math, time
     Optional (for Persian/Arabic shaping):
         pip install arabic-reshaper python-bidi
     Linux users may need: sudo apt install python3-tk

 SUPPORTED LANGUAGES:
     fa (فارسی), en (English), zh (中文), ru (Русский), ar (العربية)

 CONTROLS:
     Left click  -> Shoot at clicked point
     1 / 2 / 3   -> Cycle speed of target #1 / #2 / #3
     A / S / D   -> Set all targets to Slow / Medium / Fast
     L           -> Change language (return to language menu)
     Esc         -> Quit

 SCORING:
     Bullseye (center) = 10, rings = 7, 5, 3, 1

 COPYRIGHT:
     Copyright (c) 2025 Ali Farshbaf Khalili — ATLAS FBG Accelerator
     All rights reserved. Contact: alifarshbafkhalili@gmail.com
=====================================================================
"""

import turtle
import random
import math
import time

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    HAS_PERSIAN = True
except ImportError:
    HAS_PERSIAN = False


# ============================================================
# Language system
# ============================================================
LANG = "fa"

LANG_NAMES = {
    "fa": "فارسی",
    "en": "English",
    "zh": "中文",
    "ru": "Русский",
    "ar": "العربية",
}

T = {
    "title": {
        "fa": "تیراندازی کمان با محاسبات زنده",
        "en": "Archery with Live Calculations",
        "zh": "射箭与实时计算",
        "ru": "Стрельба из лука с живыми расчётами",
        "ar": "الرماية مع الحسابات الحية",
    },
    "score": {
        "fa": "امتیاز", "en": "Score", "zh": "分数", "ru": "Счёт", "ar": "النقاط",
    },
    "panel_title": {
        "fa": "وضعیت زنده",
        "en": "Live State",
        "zh": "实时状态",
        "ru": "Состояние",
        "ar": "الحالة الحية",
    },
    "targets": {
        "fa": "سیبل‌ها", "en": "Targets", "zh": "目标", "ru": "Мишени", "ar": "الأهداف",
    },
    "pos": {"fa": "مکان", "en": "pos", "zh": "位置", "ru": "поз", "ar": "موضع"},
    "spd": {"fa": "سرعت", "en": "spd", "zh": "速度", "ru": "скор", "ar": "سرعة"},
    "hits": {"fa": "برخورد", "en": "hits", "zh": "命中", "ru": "попад", "ar": "إصابات"},
    "effects": {"fa": "افکت", "en": "Effects", "zh": "特效", "ru": "Эффекты", "ar": "تأثيرات"},
    "keys": {"fa": "کلیدها", "en": "Keys", "zh": "按键", "ru": "Клавиши", "ar": "مفاتيح"},
    "key_targets": {
        "fa": "1/2/3 = سرعت سیبل",
        "en": "1/2/3 = target speed",
        "zh": "1/2/3 = 目标速度",
        "ru": "1/2/3 = скорость мишени",
        "ar": "1/2/3 = سرعة الهدف",
    },
    "key_all": {
        "fa": "A/S/D = همه کند/متوسط/سریع",
        "en": "A/S/D = all slow/med/fast",
        "zh": "A/S/D = 全部 慢/中/快",
        "ru": "A/S/D = все мед/ср/быс",
        "ar": "A/S/D = الكل بطيء/متوسط/سريع",
    },
    "key_lang": {
        "fa": "L = تغییر زبان",
        "en": "L = change language",
        "zh": "L = 更改语言",
        "ru": "L = сменить язык",
        "ar": "L = تغيير اللغة",
    },
    "slow": {"fa": "کند", "en": "Slow", "zh": "慢", "ru": "Медленно", "ar": "بطيء"},
    "medium": {"fa": "متوسط", "en": "Medium", "zh": "中", "ru": "Средне", "ar": "متوسط"},
    "fast": {"fa": "سریع", "en": "Fast", "zh": "快", "ru": "Быстро", "ar": "سريع"},
    "hit_center": {
        "fa": "مرکز +10", "en": "Center +10", "zh": "中心 +10",
        "ru": "Центр +10", "ar": "المركز +10",
    },
    "hit_7": {
        "fa": "خیلی خوب +7", "en": "Great +7", "zh": "太棒 +7",
        "ru": "Отлично +7", "ar": "رائع +7",
    },
    "hit_5": {
        "fa": "خوب +5", "en": "Good +5", "zh": "好 +5",
        "ru": "Хорошо +5", "ar": "جيد +5",
    },
    "hit_3": {
        "fa": "قابل قبول +3", "en": "OK +3", "zh": "可以 +3",
        "ru": "Ок +3", "ar": "مقبول +3",
    },
    "hit_1": {
        "fa": "برخورد +1", "en": "Hit +1", "zh": "击中 +1",
        "ru": "Попадание +1", "ar": "إصابة +1",
    },
    "miss": {
        "fa": "خطا", "en": "Miss", "zh": "未命中", "ru": "Промах", "ar": "خطأ",
    },
    "hint": {
        "fa": "کلیک = شلیک   |   L = زبان",
        "en": "Click = shoot   |   L = language",
        "zh": "点击 = 射击   |   L = 语言",
        "ru": "Клик = выстрел   |   L = язык",
        "ar": "نقرة = إطلاق   |   L = اللغة",
    },
    "target_label": {
        "fa": "هدف", "en": "Target", "zh": "目标", "ru": "Мишень", "ar": "هدف",
    },
    "lang_prompt": {
        "fa": "زبان خود را انتخاب کنید",
        "en": "Choose your language",
        "zh": "请选择语言",
        "ru": "Выберите язык",
        "ar": "اختر لغتك",
    },
    "lang_title": {
        "fa": "تیراندازی کمان",
        "en": "Archery Live",
        "zh": "射箭实时",
        "ru": "Стрельба из лука",
        "ar": "الرماية الحية",
    },
}


def tr(key):
    v = T.get(key)
    if isinstance(v, dict):
        return v.get(LANG, v.get("fa", key))
    return str(v)


def shape_text(text):
    """Apply RTL shaping only for Persian/Arabic."""
    if LANG not in ("fa", "ar"):
        return str(text)
    if not HAS_PERSIAN:
        return str(text)
    try:
        return get_display(arabic_reshaper.reshape(str(text)))
    except Exception:
        return str(text)


def get_font(lang, size, bold=False):
    """Return a font tuple suitable for the given language."""
    style = "bold" if bold else "normal"
    if lang == "zh":
        return ("Microsoft YaHei", size, style)
    if lang in ("fa", "ar"):
        return ("Tahoma", size, style)
    return ("Arial", size, style)


# ============================================================
# Configuration
# ============================================================
W, H = 900, 650
GROUND_Y = -150
START_X, START_Y = -340, -80
NUM_TARGETS = 3

TARGET_COLORS = ["#FFF8DC", "#1a1a1a", "#1E90FF", "#DC143C", "#FFD700"]
TARGET_DIAMETERS = [110, 88, 66, 44, 22]
TARGET_RADII = [d / 2 for d in TARGET_DIAMETERS]

SPEED_SLOW = 0.5
SPEED_MEDIUM = 1.0
SPEED_FAST = 1.8
SPEED_CYCLE = [SPEED_SLOW, SPEED_MEDIUM, SPEED_FAST]

BOUND_X = (-180, 260)
BOUND_Y = (-80, 150)


def speed_name(s):
    if s <= 0.6:
        return tr("slow")
    if s <= 1.3:
        return tr("medium")
    return tr("fast")


# ============================================================
# Drawing helpers
# ============================================================
def draw_box(t, x, y, w, h, fill, border, pensize=3):
    """
    Draw a rectangle.
    (x, y) = top-left corner.
    Rectangle extends to the right (w) and DOWN (h).
    """
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.fillcolor(fill)
    t.pencolor(border)
    t.pensize(pensize)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.right(90)
        t.forward(h)
        t.right(90)
    t.end_fill()
    t.penup()


# ============================================================
# Global state
# ============================================================
target_turtles = []
target_xs = []
target_ys = []
target_hits = []
target_pulses = []
target_labels = []
target_speeds = []
target_vxs = []
target_vys = []

score = 0
score_pen = None
panel_pen = None
lang_pen = None
switch_pen = None
active_particles = []

screen = None
lang_buttons = []
lang_ui_active = False
lang_switch_button_rect = None


# ============================================================
# Background
# ============================================================
def draw_sky():
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    top, bot = (65, 105, 225), (200, 230, 255)
    t.pensize(4)
    for i in range(0, 400, 4):
        r = i / 400
        c = tuple((top[k] * (1 - r) + bot[k] * r) / 255 for k in range(3))
        t.penup()
        t.goto(-W / 2, H / 2 - i)
        t.pendown()
        t.pencolor(c)
        t.setheading(0)
        t.forward(W)


def draw_sun():
    s = turtle.Turtle()
    s.hideturtle()
    s.speed(0)
    s.penup()
    cx, cy = 370, 250
    s.goto(cx, cy)
    for d, c in [(130, (1, .97, .85)), (100, (1, .95, .7)),
                 (75, (1, .9, .4)), (55, (1, .85, .15))]:
        s.dot(d, c)
    s.pensize(4)
    s.pencolor((1, .92, .3))
    for ang in range(0, 360, 30):
        s.penup()
        s.goto(cx, cy)
        s.setheading(ang)
        s.forward(75)
        s.pendown()
        s.forward(18)


def draw_cloud(x, y, scale):
    c = turtle.Turtle()
    c.hideturtle()
    c.speed(0)
    c.penup()
    parts = [(-45, 0, 55), (-15, 15, 75), (20, 12, 65),
             (50, -5, 50), (10, -18, 60)]
    for dx, dy, d in parts:
        c.goto(x + dx * scale, y + dy * scale)
        c.dot(d * scale, "white")


def draw_mountains():
    m = turtle.Turtle()
    m.hideturtle()
    m.speed(0)
    m.penup()
    m.goto(-W / 2 - 20, GROUND_Y)
    m.pencolor("#4A6B8A")
    m.fillcolor("#7A9BB8")
    m.pensize(2)
    m.begin_fill()
    peaks = [(0, 0), (80, 90), (160, 30), (240, 120), (340, 40),
             (440, 100), (560, 20), (680, 110), (800, 40), (940, 0)]
    for px, py in peaks:
        m.goto(-W / 2 - 20 + px, GROUND_Y + py)
    m.goto(W / 2 + 30, GROUND_Y)
    m.goto(W / 2 + 30, GROUND_Y - 30)
    m.goto(-W / 2 - 20, GROUND_Y - 30)
    m.end_fill()


def draw_ground():
    g = turtle.Turtle()
    g.hideturtle()
    g.speed(0)
    g.pensize(4)
    top, bot = (70, 160, 70), (25, 80, 25)
    for i in range(0, 220, 4):
        r = i / 220
        c = tuple((top[k] * (1 - r) + bot[k] * r) / 255 for k in range(3))
        g.penup()
        g.goto(-W / 2 - 20, GROUND_Y - i)
        g.pendown()
        g.pencolor(c)
        g.setheading(0)
        g.forward(W + 40)
    g.penup()
    g.goto(-W / 2 - 20, GROUND_Y + 2)
    g.pendown()
    g.pensize(3)
    g.pencolor("#9ACD32")
    g.setheading(0)
    g.forward(W + 40)


def draw_archer():
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.goto(-370, -160)
    t.setheading(90)
    t.pensize(7)
    t.pencolor("#3B2416")
    t.pendown()
    t.right(35); t.forward(38); t.backward(38)
    t.left(70); t.forward(38); t.backward(38)
    t.right(35)
    t.pensize(13)
    t.pencolor("#7B1F1F")
    t.forward(70)
    t.pensize(6)
    t.pencolor("#F4C430")
    t.penup(); t.forward(-20); t.pendown()
    t.right(90); t.forward(12)
    t.penup(); t.goto(-370, -60); t.dot(26, "#FFDAB9")
    t.goto(-362, -55); t.dot(4, "#222")
    t.goto(-370, -45); t.dot(28, "#2F4F4F")
    t.goto(-370, -52); t.dot(24, "#DC143C"); t.dot(22, "#2F4F4F")
    t.pensize(6); t.pencolor("#FFDAB9")
    t.penup(); t.goto(-370, -105); t.setheading(0)
    t.pendown(); t.forward(35)
    t.penup(); t.goto(-370, -100); t.setheading(180)
    t.pendown(); t.forward(20)
    t.penup(); t.goto(-335, -110)
    t.setheading(60); t.pensize(5); t.pencolor("#5C3A1E")
    t.pendown(); t.circle(28, 140)
    t.penup(); t.goto(-335, -110)
    t.pendown(); t.pensize(1); t.pencolor("#F5F5DC")
    t.goto(-350, -82)
    t.hideturtle()


# ============================================================
# Targets
# ============================================================
def create_targets():
    label_colors = ["#FFFFFF", "#FF6B6B", "#6BCBFF", "#FFD93D", "#6BFF8F"]
    speeds = [SPEED_SLOW, SPEED_MEDIUM, SPEED_FAST]
    for i in range(NUM_TARGETS):
        t = turtle.Turtle()
        t.hideturtle()
        t.speed(0)
        t.penup()
        target_turtles.append(t)
        target_xs.append(random.randint(*BOUND_X))
        target_ys.append(random.randint(*BOUND_Y))
        target_hits.append(0)
        target_pulses.append(0)
        target_labels.append(label_colors[i % 5])
        target_speeds.append(speeds[i % 3])
        target_vxs.append(random.choice([-1, 1]) * random.uniform(2, 4))
        target_vys.append(random.choice([-1, 1]) * random.uniform(1, 2))
        draw_target(i)


def draw_target(i):
    t = target_turtles[i]
    x, y = target_xs[i], target_ys[i]
    t.clear()
    t.goto(x, y)
    pulse_size = TARGET_DIAMETERS[0] + 20 + target_pulses[i]
    t.dot(pulse_size, "#FFF4B0")
    for color, size in zip(TARGET_COLORS, TARGET_DIAMETERS):
        t.dot(size, color)
    t.goto(x - 4, y + 4)
    t.dot(6, "white")
    # Label BELOW the target
    t.goto(x, y - TARGET_DIAMETERS[0] / 2 - 18)
    t.color(target_labels[i])
    label_text = f"{tr('target_label')} #{i + 1}"
    t.write(shape_text(label_text), align="center",
            font=get_font(LANG, 12, True))


def tick_target(i):
    target_pulses[i] = 3 + 3 * math.sin(time.time() * 3 + i)


def update_target_movement(i):
    target_xs[i] += target_vxs[i] * target_speeds[i]
    target_ys[i] += target_vys[i] * target_speeds[i]
    if target_xs[i] <= BOUND_X[0] or target_xs[i] >= BOUND_X[1]:
        target_vxs[i] *= -1
        target_xs[i] = max(BOUND_X[0], min(BOUND_X[1], target_xs[i]))
    if target_ys[i] <= BOUND_Y[0] or target_ys[i] >= BOUND_Y[1]:
        target_vys[i] *= -1
        target_ys[i] = max(BOUND_Y[0], min(BOUND_Y[1], target_ys[i]))


def score_for_target(i, point):
    d = math.dist(point, (target_xs[i], target_ys[i]))
    if d <= TARGET_RADII[4]:
        return 10
    if d <= TARGET_RADII[3]:
        return 7
    if d <= TARGET_RADII[2]:
        return 5
    if d <= TARGET_RADII[1]:
        return 3
    if d <= TARGET_RADII[0]:
        return 1
    return 0


# ============================================================
# Speed controls
# ============================================================
def cycle_target_speed(idx):
    if idx >= NUM_TARGETS:
        return
    cur = target_speeds[idx]
    try:
        i = SPEED_CYCLE.index(cur)
    except ValueError:
        i = 1
    target_speeds[idx] = SPEED_CYCLE[(i + 1) % len(SPEED_CYCLE)]
    target_pulses[idx] = 20
    update_scoreboard(
        f"{tr('target_label')} #{idx + 1} -> {speed_name(target_speeds[idx])}"
    )


def set_all_speeds(speed):
    for i in range(NUM_TARGETS):
        target_speeds[i] = speed
        target_pulses[i] = 15
    update_scoreboard(f"{tr('targets')} -> {speed_name(speed)}")


# ============================================================
# Arrow
# ============================================================
def fly_arrow(tx, ty):
    sx, sy = START_X, START_Y
    dx, dy = tx - sx, ty - sy
    angle = math.degrees(math.atan2(dy, dx))
    distance = math.hypot(dx, dy)

    arrow = turtle.Turtle()
    arrow.hideturtle()
    arrow.speed(0)
    arrow.penup()
    arrow.goto(sx, sy)
    arrow.shape("arrow")
    arrow.shapesize(1.3, 2.2)
    arrow.color("#8B4513")
    arrow.setheading(angle)
    arrow.showturtle()

    trail = turtle.Turtle()
    trail.hideturtle()
    trail.speed(0)
    trail.penup()
    trail.goto(sx, sy)
    trail.pensize(3)
    trail.pencolor("#FFA500")

    steps = 15
    step_size = distance / steps
    for _ in range(steps):
        arrow.forward(step_size)
        trail.pendown()
        trail.goto(arrow.pos())
        screen.update()
        time.sleep(0.02)

    landing = arrow.pos()
    arrow.hideturtle()
    arrow.clear()
    trail.clear()
    trail.hideturtle()
    return landing


# ============================================================
# Particles
# ============================================================
def spawn_burst(x, y, color):
    for _ in range(14):
        t = turtle.Turtle()
        t.hideturtle()
        t.speed(0)
        t.penup()
        t.goto(x, y)
        ang = random.uniform(0, 2 * math.pi)
        spd = random.uniform(4, 10)
        life = random.randint(10, 18)
        t.dot(7, color)
        active_particles.append([t, ang, spd, life])


def update_particles():
    alive = []
    for p in active_particles:
        t, ang, spd, life = p
        nx = t.xcor() + spd * math.cos(ang)
        ny = t.ycor() + spd * math.sin(ang)
        t.clear()
        if life > 0:
            t.goto(nx, ny)
            t.dot(max(1, life // 3), "#FFD700")
            p[3] = life - 1
            alive.append(p)
        else:
            t.hideturtle()
    active_particles[:] = alive


# ============================================================
# Scoreboard
# ============================================================
def init_scoreboard():
    global score_pen
    score_pen = turtle.Turtle()
    score_pen.hideturtle()
    score_pen.speed(0)
    update_scoreboard(tr("hint"))


def update_scoreboard(message=""):
    score_pen.clear()
    # Box: top-left at (-435, 325), width 400, height 85
    draw_box(score_pen, -435, 325, 400, 85,
             fill="#1a1a1a", border="#FFD700", pensize=3)

    # Line 1: Score (y = 295)
    score_pen.goto(-420, 295)
    score_pen.color("#FFD700")
    score_text = f"{tr('score')}: {score}"
    score_pen.write(shape_text(score_text), align="left",
                    font=get_font(LANG, 18, True))

    # Line 2: Message (y = 265)
    if message:
        score_pen.goto(-420, 265)
        score_pen.color("#FFFFFF")
        score_pen.write(shape_text(message), align="left",
                        font=get_font(LANG, 12))


# ============================================================
# Live panel
# ============================================================
def init_panel():
    global panel_pen
    panel_pen = turtle.Turtle()
    panel_pen.hideturtle()
    panel_pen.speed(0)


def draw_panel():
    panel_pen.clear()
    # Box: top-left at (165, 320), width 285, height 275
    X0, Y0, PW, PH = 165, 320, 285, 275
    draw_box(panel_pen, X0, Y0, PW, PH,
             fill="#0a0a0a", border="#00FFCC", pensize=3)

    # Title at y = Y0 - 20
    panel_pen.goto(X0 + PW / 2, Y0 - 20)
    panel_pen.color("#00FFCC")
    panel_pen.write(shape_text(tr("panel_title")), align="center",
                    font=get_font(LANG, 13, True))

    # Divider line
    panel_pen.goto(X0 + 12, Y0 - 35)
    panel_pen.pendown()
    panel_pen.pensize(1)
    panel_pen.setheading(0)
    panel_pen.forward(PW - 24)
    panel_pen.penup()

    # Build state rows (each row = 22 px)
    rows = []
    rows.append((tr("targets"), f"{NUM_TARGETS}"))
    for i in range(min(NUM_TARGETS, 3)):
        rows.append((f"#{i+1} {tr('pos')}",
                     f"({int(target_xs[i])},{int(target_ys[i])})"))
        rows.append((f"#{i+1} {tr('spd')}",
                     f"{speed_name(target_speeds[i])} | {tr('hits')}:{target_hits[i]}"))
    rows.append((tr("effects"), f"{len(active_particles)}"))
    rows.append((tr("score"), f"{score}"))
    rows.append((tr("keys"), ""))
    rows.append(("1/2/3", tr("key_targets")))
    rows.append(("A/S/D", tr("key_all")))
    rows.append(("L", tr("key_lang")))

    y = Y0 - 55
    for key, val in rows:
        # Key at left column (x = X0 + 12)
        panel_pen.goto(X0 + 12, y)
        panel_pen.color("#00FFCC")
        panel_pen.write(shape_text(key), align="left",
                        font=get_font(LANG, 10, True))
        # Value at right column (x = X0 + 130)
        panel_pen.goto(X0 + 130, y)
        panel_pen.color("#FFFFFF")
        panel_pen.write(shape_text(str(val)), align="left",
                        font=get_font(LANG, 10))
        y -= 20


# ============================================================
# Language selection UI (no flags — text only)
# ============================================================
def draw_language_menu():
    global lang_pen, lang_buttons, lang_ui_active
    if lang_pen is None:
        lang_pen = turtle.Turtle()
        lang_pen.hideturtle()
        lang_pen.speed(0)
    lang_pen.clear()
    lang_buttons = []
    lang_ui_active = True

    # Dark overlay
    draw_box(lang_pen, -W / 2, H / 2, W, H,
             fill="#1A2A3A", border="#1A2A3A", pensize=1)

    # Title
    lang_pen.goto(0, 250)
    lang_pen.color("#FFFFFF")
    lang_pen.write(shape_text(tr("lang_title")), align="center",
                   font=get_font("en", 22, True))

    # Prompt
    lang_pen.goto(0, 205)
    lang_pen.color("#FFD700")
    lang_pen.write(shape_text(tr("lang_prompt")), align="center",
                   font=get_font("en", 14))

    # Language cards
    langs = ["fa", "en", "zh", "ru", "ar"]
    card_w, card_h = 150, 90
    gap = 15
    total_w = len(langs) * card_w + (len(langs) - 1) * gap
    start_x = -total_w // 2
    card_y = 100

    colors = [
        "#2E8B57",  # fa - green
        "#2878D0",  # en - blue
        "#C81E2D",  # zh - red
        "#6A4C93",  # ru - purple
        "#B8860B",  # ar - gold
    ]

    for i, lang in enumerate(langs):
        x = start_x + i * (card_w + gap)
        y = card_y
        draw_box(lang_pen, x, y, card_w, card_h,
                 fill=colors[i], border="#FFFFFF", pensize=2)
        # Language name centered
        lang_pen.goto(x + card_w / 2, y - card_h / 2 - 8)
        lang_pen.color("#FFFFFF")
        lang_pen.write(LANG_NAMES[lang], align="center",
                       font=get_font(lang, 16, True))
        lang_buttons.append((x, y, card_w, card_h, lang))

    # Footer
    lang_pen.goto(0, -230)
    lang_pen.color("#AAAAAA")
    lang_pen.write("ATLAS FBG - alifarshbafkhalili@gmail.com",
                   align="center", font=get_font("en", 10))


def hide_language_menu():
    global lang_ui_active
    if lang_pen is not None:
        lang_pen.clear()
    lang_ui_active = False


def set_language(lang):
    global LANG
    LANG = lang
    hide_language_menu()
    if screen is not None:
        screen.title(shape_text(tr("title")) + " - ATLAS FBG")
    update_scoreboard(tr("hint"))


# ============================================================
# Language switch button (globe + arrows) — no flags
# ============================================================
def draw_lang_switch_button():
    global lang_switch_button_rect, switch_pen
    if switch_pen is None:
        switch_pen = turtle.Turtle()
        switch_pen.hideturtle()
        switch_pen.speed(0)
    p = switch_pen
    p.clear()

    bx, by, bw, bh = -440, 345, 110, 34
    draw_box(p, bx, by, bw, bh,
             fill="#2A4A6A", border="#FFFFFF", pensize=2)

    # Globe icon (circle + lines)
    cx, cy, r = bx + 20, by - bh / 2, 10
    p.penup()
    p.goto(cx, cy - r)
    p.pencolor("#FFFFFF")
    p.pensize(2)
    p.pendown()
    p.circle(r)
    p.penup()
    p.goto(cx - r, cy)
    p.pendown()
    p.goto(cx + r, cy)
    p.penup()
    p.goto(cx, cy - r)
    p.pendown()
    p.goto(cx, cy + r)
    p.penup()

    # Language code
    p.goto(bx + 42, cy - 7)
    p.color("#FFFFFF")
    p.write(LANG.upper(), align="left", font=get_font("en", 12, True))

    lang_switch_button_rect = (bx, by, bw, bh)


# ============================================================
# Click handler
# ============================================================
def on_click(x, y):
    global score
    if lang_ui_active:
        for (bx, by, bw, bh, lang) in lang_buttons:
            if bx <= x <= bx + bw and by - bh <= y <= by:
                set_language(lang)
                return
        return

    if lang_switch_button_rect is not None:
        bx, by, bw, bh = lang_switch_button_rect
        if bx <= x <= bx + bw and by - bh <= y <= by:
            draw_language_menu()
            return

    if x < START_X:
        return

    landing = fly_arrow(x, y)

    hit_index = -1
    best_bonus = 0
    for i in range(NUM_TARGETS):
        b = score_for_target(i, landing)
        if b > best_bonus:
            best_bonus = b
            hit_index = i

    if hit_index != -1:
        target_hits[hit_index] += 1
        spawn_burst(landing[0], landing[1], "#FFD700")
        key = {10: "hit_center", 7: "hit_7", 5: "hit_5",
               3: "hit_3", 1: "hit_1"}.get(best_bonus, "miss")
        msg = f"{tr('target_label')} #{hit_index + 1} -> {tr(key)}"
    else:
        msg = tr("miss")

    score += best_bonus
    update_scoreboard(msg)
    time.sleep(0.15)
    screen.update()


# ============================================================
# Main loop
# ============================================================
def animate():
    if not lang_ui_active:
        for i in range(NUM_TARGETS):
            tick_target(i)
            update_target_movement(i)
            draw_target(i)
        update_particles()
        draw_panel()
    draw_lang_switch_button()
    screen.update()
    screen.ontimer(animate, 50)


# ============================================================
# Start
# ============================================================
def main():
    global screen
    screen = turtle.Screen()
    screen.title("Archery with Live Calculations - ATLAS FBG")
    screen.bgcolor("#B0E0FF")
    screen.setup(width=W, height=H)
    screen.tracer(0)

    draw_sky()
    draw_sun()
    for cx, cy, s in [(-280, 210, 1.3), (-40, 250, 1.0), (200, 220, 1.1)]:
        draw_cloud(cx, cy, s)
    draw_mountains()
    draw_ground()
    draw_archer()
    create_targets()
    init_scoreboard()
    init_panel()

    draw_language_menu()
    draw_lang_switch_button()
    screen.update()

    screen.onkey(lambda: cycle_target_speed(0), "1")
    screen.onkey(lambda: cycle_target_speed(1), "2")
    screen.onkey(lambda: cycle_target_speed(2), "3")
    screen.onkey(lambda: set_all_speeds(SPEED_SLOW), "a")
    screen.onkey(lambda: set_all_speeds(SPEED_MEDIUM), "s")
    screen.onkey(lambda: set_all_speeds(SPEED_FAST), "d")
    screen.onkey(lambda: draw_language_menu(), "l")
    screen.onkey(screen.bye, "Escape")
    screen.listen()

    screen.onclick(on_click, 1)
    animate()
    screen.mainloop()


if __name__ == "__main__":
    main()