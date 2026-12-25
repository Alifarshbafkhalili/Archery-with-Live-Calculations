<div align="center">

# 🏹 Archery with Live Calculations
# 🏹 تیراندازی کمان با محاسبات زنده

**A Gamified Educational Mini-Game — Physics, Math & Programming**
**مینی‌گیم آموزشی گیمیفای‌شده — فیزیک، ریاضی و برنامه‌نویسی**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)]()
[![Languages](https://img.shields.io/badge/Languages-5-orange)]()
[![Educational](https://img.shields.io/badge/Educational-Physics%20%7C%20Math%20%7C%20Code-purple)]()

**An ATLAS FBG Accelerator Production**
**اثری از شتابدهنده فرا بعد گستران اطلس ATLAS FBG**
📧 [alifarshbafkhalili@gmail.com](mailto:alifarshbafkhalili@gmail.com)

</div>

---

## 🌍 Languages / زبان‌ها / Языки / 语言 / اللغات

| Language | فارسی | English | Русский | 中文 | العربية |
|----------|-------|---------|---------|------|---------|
| **Code** | `fa` | `en` | `ru` | `zh` | `ar` |
| **Direction** | RTL | LTR | LTR | LTR | RTL |

The game starts with a **language selection screen**. All UI text is displayed in the chosen language.

بازی با **صفحهٔ انتخاب زبان** شروع می‌شود. تمام متن‌های رابط کاربری به زبان انتخابی نمایش داده می‌شوند.

---

## 🇬🇧 English

### About the Game
**Archery with Live Calculations** is a single-player archery game built with Python's `turtle` library. The player clicks on moving targets to shoot arrows. A **live panel** shows the real-time state of every target (position, speed, hits), and the player can control each target's speed. This is an **educational mini-game** that teaches physics, mathematics, and programming concepts through play.

### 🎓 What This Game Teaches

| Concept | Where in the Code | What You Learn |
|---------|-------------------|----------------|
| **Trigonometry** | `math.atan2(dy, dx)` | How to compute the launch angle from coordinates |
| **Pythagorean Theorem** | `math.hypot(dx, dy)` | Euclidean distance between two points |
| **Coordinate Geometry** | `target_xs[i]`, `target_ys[i]` | Working with 2D Cartesian coordinates |
| **Circle Geometry** | `TARGET_RADII`, `math.dist` | Hit detection by distance from center |
| **Sine Wave** | `3 * math.sin(time.time() * 3 + i)` | Periodic oscillation for pulsing effect |
| **Vector Decomposition** | `dx, dy = tx - sx, ty - sy` | Breaking motion into x and y components |
| **Event-Driven Programming** | `screen.onclick`, `screen.onkey` | Reacting to user input |
| **Game Loop** | `screen.ontimer(animate, 50)` | 20 FPS simulation loop |
| **Particle System** | `spawn_burst`, `update_particles` | Simple physics simulation |
| **Parallel Lists** | 9 `target_*` lists | ⚠️ Why OOP is often better |
| **Global Variables** | `score`, `active_particles` | ⚠️ Variable scope pitfalls |
| **Internationalization (i18n)** | `T` dict, `tr()`, `shape_text()` | Multi-language support & RTL |

### ✨ Features
- 🎯 Single-player, click-to-shoot archery
- 🎪 3 moving targets with different speeds
- ⚡ Speed control per target (`1/2/3`) and for all (`A/S/D`)
- 📊 Live panel showing target positions, speeds, and hits
- 🧮 Bullseye scoring: 10, 7, 5, 3, 1
- 💥 Particle burst on hit
- 🌐 5 languages: فارسی, English, 中文, Русский, العربية
- 🔄 Language switch button on all screens
- ⚡ Zero external dependencies (optional: arabic-reshaper for RTL)
- 🖥️ Works on Windows, macOS, Linux

### 📋 Requirements
- **Python 3.8+**
- **Tkinter** (usually included with Python)
- On Linux: `sudo apt install python3-tk`
- Optional for Persian/Arabic shaping: `pip install arabic-reshaper python-bidi`

### ⚙️ Installation
```bash
# 1. Clone the repository
git clone https://github.com/USERNAME/Archery-Live-Calculations.git
cd Archery-Live-Calculations

# 2. (Optional) Install Persian/Arabic shaping libraries
pip install arabic-reshaper python-bidi

# 3. Run the game
python archery_live_calculations.py
```

### 🎮 Controls
| Key | Action |
|-----|--------|
| **Left click** | Shoot at clicked point |
| `1` / `2` / `3` | Cycle speed of target #1 / #2 / #3 |
| `A` / `S` / `D` | Set all targets to Slow / Medium / Fast |
| `L` | Change language |
| `Esc` | Quit |

### 📊 Scoring
| Ring | Points |
|------|--------|
| Bullseye (center) | 10 |
| Second ring | 7 |
| Third ring | 5 |
| Fourth ring | 3 |
| Outer ring | 1 |

### 🧠 How to Use It in the Classroom
1. **Physics teacher:** Demonstrate launch angle, vector decomposition, and straight-line motion.
2. **Math teacher:** Show trigonometry (`atan2`), Pythagorean theorem (`hypot`), and coordinate geometry.
3. **Programming teacher:** Read the source code with students — explain functions, loops, global variables, and why OOP would help.
4. **Students:** Play, observe the live panel, and experiment with target speeds.

---

## 🇮🇷 فارسی

### دربارهٔ بازی
**تیراندازی کمان با محاسبات زنده** یک بازی تیراندازی تک‌نفره با کتابخانهٔ `turtle` پایتون است. بازیکن روی اهداف متحرک کلیک می‌کند تا تیر شلیک کند. یک **پنل زنده** وضعیت لحظه‌ای هر هدف (مکان، سرعت، تعداد برخورد) را نشان می‌دهد و بازیکن می‌تواند سرعت هر هدف را کنترل کند. این یک **مینی‌گیم آموزشی** است که مفاهیم فیزیک، ریاضی و برنامه‌نویسی را از طریق بازی آموزش می‌دهد.

### 🎓 این بازی چه چیزی آموزش می‌دهد؟

| مفهوم | کجای کد | چه یاد می‌گیری |
|-------|---------|----------------|
| **مثلثات** | `math.atan2(dy, dx)` | محاسبهٔ زاویهٔ شلیک از مختصات |
| **قضیهٔ فیثاغورس** | `math.hypot(dx, dy)` | فاصلهٔ اقلیدسی بین دو نقطه |
| **هندسهٔ مختصات** | `target_xs[i]`, `target_ys[i]` | کار با مختصات دکارتی دوبعدی |
| **هندسهٔ دایره** | `TARGET_RADII`, `math.dist` | تشخیص برخورد بر اساس فاصله از مرکز |
| **موج سینوسی** | `3 * math.sin(time.time() * 3 + i)` | نوسان دوره‌ای برای افکت pulsing |
| **تجزیهٔ بردار** | `dx, dy = tx - sx, ty - sy` | تجزیهٔ حرکت به مؤلفه‌های x و y |
| **برنامه‌نویسی رویدادمحور** | `screen.onclick`, `screen.onkey` | واکنش به ورودی کاربر |
| **حلقهٔ بازی** | `screen.ontimer(animate, 50)` | حلقهٔ شبیه‌سازی ۲۰ FPS |
| **سیستم ذرات** | `spawn_burst`, `update_particles` | شبیه‌سازی فیزیک ساده |
| **لیست‌های موازی** | ۹ لیست `target_*` | ⚠️ چرا OOP اغلب بهتر است |
| **متغیرهای global** | `score`, `active_particles` | ⚠️ دامنهٔ متغیرها |
| **چندزبانه (i18n)** | `T` dict, `tr()`, `shape_text()` | پشتیبانی چندزبانه و RTL |

### ✨ ویژگی‌ها
- 🎯 تیراندازی تک‌نفره با کلیک
- 🎪 ۳ هدف متحرک با سرعت‌های مختلف
- ⚡ کنترل سرعت هر هدف (`1/2/3`) و همه (`A/S/D`)
- 📊 پنل زنده با مکان، سرعت و برخورد هر هدف
- 🧮 امتیازدهی مرکز: ۱۰، ۷، ۵، ۳، ۱
- 💥 افکت ذرات هنگام برخورد
- 🌐 ۵ زبان: فارسی، English، 中文، Русский، العربية
- 🔄 دکمهٔ تغییر زبان در همهٔ صفحات
- ⚡ بدون وابستگی خارجی (اختیاری: arabic-reshaper برای RTL)
- 🖥️ روی Windows، macOS، Linux اجرا می‌شود

### 📋 نیازمندی‌ها
- **Python 3.8+**
- **Tkinter** (معمولاً همراه پایتون نصب است)
- در لینوکس: `sudo apt install python3-tk`
- اختیاری برای شکل‌دهی فارسی/عربی: `pip install arabic-reshaper python-bidi`

### ⚙️ نصب
```bash
# ۱. دریافت مخزن
git clone https://github.com/USERNAME/Archery-Live-Calculations.git
cd Archery-Live-Calculations

# ۲. (اختیاری) نصب کتابخانه‌های شکل‌دهی فارسی/عربی
pip install arabic-reshaper python-bidi

# ۳. اجرای بازی
python archery_live_calculations.py
```

### 🎮 کنترل‌ها
| کلید | عملکرد |
|------|--------|
| **کلیک چپ** | شلیک به نقطهٔ کلیک‌شده |
| `1` / `2` / `3` | چرخش سرعت هدف #1 / #2 / #3 |
| `A` / `S` / `D` | همهٔ اهداف: کند / متوسط / سریع |
| `L` | تغییر زبان |
| `Esc` | خروج |

### 📊 امتیازدهی
| حلقه | امتیاز |
|------|--------|
| مرکز (سیبل) | ۱۰ |
| حلقهٔ دوم | ۷ |
| حلقهٔ سوم | ۵ |
| حلقهٔ چهارم | ۳ |
| حلقهٔ بیرونی | ۱ |

### 🧠 نحوهٔ استفاده در کلاس درس
1. **دبیر فیزیک:** زاویهٔ پرتاب، تجزیهٔ بردار و حرکت خطی را نشان دهد.
2. **دبیر ریاضی:** مثلثات (`atan2`)، قضیهٔ فیثاغورس (`hypot`) و هندسهٔ مختصات را آموزش دهد.
3. **دبیر برنامه‌نویسی:** کد منبع را با دانش‌آموزان بخواند — توابع، حلقه‌ها، متغیرهای global و چرایی برتری OOP را توضیح دهد.
4. **دانش‌آموزان:** بازی کنند، پنل زنده را ببینند و با سرعت اهداف آزمایش کنند.

---

## 🇷🇺 Русский

### О игре
**Стрельба из лука с живыми расчётами** — одиночная игра, построенная на библиотеке `turtle`. Игрок кликает по движущимся мишеням, чтобы выстрелить. **Живая панель** показывает состояние каждой мишени (позиция, скорость, попадания), а игрок может управлять скоростью каждой мишени. Это **образовательная мини-игра**, обучающая физике, математике и программированию через игру.

### ✨ Возможности
- 🎯 Одиночная стрельба по клику
- 🎪 3 движущиеся мишени с разной скоростью
- ⚡ Управление скоростью (`1/2/3` для каждой, `A/S/D` для всех)
- 📊 Живая панель с позициями, скоростями и попаданиями
- 🧮 Очки: центр 10, кольца 7, 5, 3, 1
- 💥 Взрыв частиц при попадании
- 🌐 5 языков: فارسی, English, 中文, Русский, العربية
- 🔄 Кнопка смены языка на всех экранах
- ⚡ Без внешних зависимостей (опционально: arabic-reshaper)
- 🖥️ Работает на Windows, macOS, Linux

### 📋 Требования
- **Python 3.8+**
- **Tkinter** (обычно входит в Python)
- Linux: `sudo apt install python3-tk`
- Опционально: `pip install arabic-reshaper python-bidi`

### ⚙️ Установка
```bash
git clone https://github.com/USERNAME/Archery-Live-Calculations.git
cd Archery-Live-Calculations
pip install arabic-reshaper python-bidi
python archery_live_calculations.py
```

### 🎮 Управление
| Клавиша | Действие |
|---------|----------|
| **Левый клик** | Выстрел в точку клика |
| `1` / `2` / `3` | Скорость мишени #1 / #2 / #3 |
| `A` / `S` / `D` | Все мишени: медленно / средне / быстро |
| `L` | Сменить язык |
| `Esc` | Выход |

---

## 🇨🇳 中文

### 关于游戏
**射箭与实时计算** 是一款使用 Python `turtle` 库构建的单人射箭游戏。玩家点击移动目标来射箭。**实时面板**显示每个目标的实时状态（位置、速度、命中次数），玩家可以控制每个目标的速度。这是一款**教育类迷你游戏**，通过游戏教授物理、数学和编程概念。

### ✨ 功能特点
- 🎯 单人点击射击射箭
- 🎪 3 个不同速度的移动目标
- ⚡ 速度控制（`1/2/3` 每个目标，`A/S/D` 全部）
- 📊 实时面板显示位置、速度和命中次数
- 🧮 计分：中心 10，环 7、5、3、1
- 💥 命中时粒子爆炸
- 🌐 5 种语言：فارسی, English, 中文, Русский, العربية
- 🔄 所有屏幕上的语言切换按钮
- ⚡ 无外部依赖（可选：arabic-reshaper）
- 🖥️ 支持 Windows、macOS、Linux

### 📋 系统要求
- **Python 3.8+**
- **Tkinter**（通常随 Python 附带）
- Linux：`sudo apt install python3-tk`
- 可选：`pip install arabic-reshaper python-bidi`

### ⚙️ 安装
```bash
git clone https://github.com/USERNAME/Archery-Live-Calculations.git
cd Archery-Live-Calculations
pip install arabic-reshaper python-bidi
python archery_live_calculations.py
```

### 🎮 操作
| 按键 | 功能 |
|------|------|
| **左键** | 在点击处射击 |
| `1` / `2` / `3` | 目标 #1 / #2 / #3 的速度 |
| `A` / `S` / `D` | 所有目标：慢 / 中 / 快 |
| `L` | 更改语言 |
| `Esc` | 退出 |

---

## 🇸🇦 العربية

### عن اللعبة
**الرماية مع الحسابات الحية** هي لعبة رماية فردية مبنية بمكتبة `turtle`. ينقر اللاعب على الأهداف المتحركة لإطلاق السهام. تعرض **لوحة حية** حالة كل هدف (الموضع، السرعة، الإصابات)، ويمكن للاعب التحكم في سرعة كل هدف. هذه **لعبة تعليمية مصغرة** تعلّم الفيزياء والرياضيات والبرمجة من خلال اللعب.

### ✨ المميزات
- 🎯 رماية فردية بالنقر
- 🎪 3 أهداف متحركة بسرعات مختلفة
- ⚡ التحكم في السرعة (`1/2/3` لكل هدف، `A/S/D` للكل)
- 📊 لوحة حية تعرض المواضع والسرعات والإصابات
- 🧮 النقاط: المركز 10، الحلقات 7، 5، 3، 1
- 💥 انفجار جزيئات عند الإصابة
- 🌐 5 لغات: فارسی, English, 中文, Русский, العربية
- 🔄 زر تغيير اللغة في جميع الشاشات
- ⚡ بدون تبعيات خارجية (اختياري: arabic-reshaper)
- 🖥️ يعمل على Windows و macOS و Linux

### 📋 المتطلبات
- **Python 3.8+**
- **Tkinter** (مضمنة عادةً مع Python)
- Linux: `sudo apt install python3-tk`
- اختياري: `pip install arabic-reshaper python-bidi`

### ⚙️ التثبيت
```bash
git clone https://github.com/USERNAME/Archery-Live-Calculations.git
cd Archery-Live-Calculations
pip install arabic-reshaper python-bidi
python archery_live_calculations.py
```

### 🎮 التحكم
| المفتاح | الإجراء |
|---------|---------|
| **نقرة يسار** | إطلاق نحو نقطة النقر |
| `1` / `2` / `3` | سرعة الهدف #1 / #2 / #3 |
| `A` / `S` / `D` | جميع الأهداف: بطيء / متوسط / سريع |
| `L` | تغيير اللغة |
| `Esc` | خروج |

---

## 🏢 About ATLAS FBG / دربارهٔ ATLAS FBG

**ATLAS FBG Accelerator** is ready to collaborate on building **full original versions** and even **metaverse, virtual reality (VR), and augmented reality (AR)** editions of this project.

**شتابدهندهٔ ATLAS FBG** آمادهٔ همکاری برای ساخت **نسخه‌های اصلی** و حتی **نسخه‌های متاورس، واقعیت مجازی (VR) و واقعیت افزوده (AR)** این پروژه است.

### 📞 Contact / تماس
📧 **Email:** [alifarshbafkhalili@gmail.com](mailto:alifarshbafkhalili@gmail.com)

---

## 🗺️ Roadmap / نقشهٔ راه

- [x] v0.1 — Initial release (educational physics & math game, 5 languages)
- [ ] v0.2 — Classroom mode (teacher dashboard, lesson plans)
- [ ] v0.3 — Additional subjects (chemistry, biology simulations)
- [ ] Mobile version (Android / iOS)
- [ ] Metaverse edition
- [ ] VR edition
- [ ] AR edition

---

## 📄 License / مجوز

MIT License — see [LICENSE](LICENSE)

---

## 👤 Author / نویسنده

**Ali Farshbaf Khalili** — *ATLAS FBG Accelerator*
**علی فرشباف خلیلی** — *شتابدهنده فرا بعد گستران اطلس ATLAS FBG*
📧 [alifarshbafkhalili@gmail.com](mailto:alifarshbafkhalili@gmail.com)

---

<div align="center">

**Made with ❤️ by ATLAS FBG Accelerator**
**ساخته‌شده با ❤️ توسط شتابدهندهٔ ATLAS FBG**

</div>