import math as m
import random as r
import turtle as t


# 타원 좌표 계산 함수
def drawX(a, i):
  angle = m.radians(i)
  return a * m.cos(angle)


def drawY(b, i):
  angle = m.radians(i)
  return b * m.sin(angle)


# 케이크 한 단을 그리는 함수
def draw_tier(rx, ry, bottom_y, height, side_color, top_color, cream_color):
  top_y = bottom_y + height

  # 1. 옆면 기둥
  t.pu()
  t.goto(rx, bottom_y)
  t.pd()
  t.pencolor(side_color)
  t.begin_fill()
  for i in range(180):
    t.goto(drawX(rx, -i), drawY(ry, -i) + bottom_y)
  t.goto(-rx, top_y)
  for i in range(180, 360):
    t.goto(drawX(rx, i), drawY(ry, i) + top_y)
  t.goto(rx, bottom_y)
  t.fillcolor(side_color)
  t.end_fill()

  # 2. 하단 크림 띠 장식
  t.pu()
  t.goto(rx, bottom_y)
  t.pd()
  t.pencolor(cream_color)
  t.begin_fill()
  for i in range(180):
    t.goto(drawX(rx, -i), drawY(ry, -i) + bottom_y + 7)
  t.goto(-rx, bottom_y)
  for i in range(180, 360):
    t.goto(drawX(rx, i), drawY(ry, i) + bottom_y)
  t.fillcolor(cream_color)
  t.end_fill()

  # 3. 윗면 바깥 크림
  t.pu()
  t.goto(rx, top_y)
  t.pd()
  t.pencolor("#fff0f3")
  t.begin_fill()
  for i in range(360):
    t.goto(drawX(rx, i), drawY(ry, i) + top_y)
  t.fillcolor("#fff0f3")
  t.end_fill()

  # 4. 윗면 안쪽 시럽/크림
  inner_rx = rx * 0.9
  inner_ry = ry * 0.9
  t.pu()
  t.goto(inner_rx, top_y)
  t.pd()
  t.pencolor("#fff9fb")
  t.begin_fill()
  for i in range(360):
    t.goto(drawX(inner_rx, i), drawY(inner_ry, i) + top_y)
  t.fillcolor(top_color)
  t.end_fill()


# 촛불 하나를 그리는 함수
def draw_candle(cx, cy, body_color):
  # 초 몸통
  t.pu()
  t.goto(cx + 5, cy)
  t.pd()
  t.pencolor(body_color)
  t.begin_fill()
  for i in range(180):
    t.goto(cx + drawX(5, -i), cy + drawY(2, -i))
  t.goto(cx - 5, cy + 40)
  for i in range(180, 360):
    t.goto(cx + drawX(5, i), cy + 40 + drawY(2, i))
  t.goto(cx + 5, cy)
  t.fillcolor(body_color)
  t.end_fill()

  # 심지
  t.pu()
  t.goto(cx, cy + 40)
  t.pd()
  t.pencolor("#333333")
  t.pensize(2)
  t.goto(cx, cy + 46)
  t.pensize(1)

  # 불꽃 (바깥 주황 + 안쪽 노랑)
  t.pu()
  t.goto(cx, cy + 46)
  t.pd()
  t.pencolor("#FF6600")
  t.begin_fill()
  for i in range(360):
    t.goto(cx + drawX(4.5, i), cy + 55 + drawY(9, i))
  t.fillcolor("#FF9900")
  t.end_fill()

  t.pu()
  t.goto(cx, cy + 48)
  t.pd()
  t.pencolor("#FFFF00")
  t.begin_fill()
  for i in range(360):
    t.goto(cx + drawX(2.5, i), cy + 53 + drawY(5, i))
  t.fillcolor("#FFFF66")
  t.end_fill()


# 폭죽 색상 리스트
color = [
    "#FF0000",
    "#FF7F00",
    "#FFFF00",
    "#00FF00",
    "#0000FF",
    "#4B0082",
    "#9400D3",
    "#FF69B4",
]

t.speed(0)
t.delay(0)
t.bgcolor("#FFFFFF")
t.setup(800, 650)

# 접시 그리기
t.pu()
t.goto(160, -80)
t.pd()
t.pencolor("white")
t.begin_fill()
for i in range(360):
  t.goto(drawX(160, i), drawY(64, i) - 80)
t.fillcolor("#fef5f7")
t.end_fill()

t.begin_fill()
for i in range(180):
  t.goto(drawX(160, -i), drawY(74, -i) - 80)
for i in range(180, 360):
  t.goto(drawX(160, i), drawY(64, i) - 80)
t.fillcolor("#f2d7dd")
t.end_fill()

# --- 3단 케이크 그리기 ---
draw_tier(
    rx=130,
    ry=52,
    bottom_y=-80,
    height=65,
    side_color="#99FFFF",
    top_color="#FFCCCC",
    cream_color="#ffa79d",
)
draw_tier(
    rx=95,
    ry=38,
    bottom_y=-15,
    height=55,
    side_color="#FFB6C1",
    top_color="#FFFACD",
    cream_color="#FF69B4",
)
draw_tier(
    rx=65,
    ry=26,
    bottom_y=40,
    height=45,
    side_color="#FFF5BA",
    top_color="#FFCCCC",
    cream_color="#FFB347",
)

# --- 맨 위(3단, y=85)에 촛불 3개 그리기 ---
draw_candle(-28, 86, "#FF6699")
draw_candle(0, 83, "#66CCFF")
draw_candle(28, 86, "#FFCC33")

# 폭죽/장식 점 찍기
for i in range(50):
  t.pu()
  x = r.randint(-380, 380)
  y = r.randint(150, 300)
  t.goto(x, y)
  t.pd()
  t.dot(r.randint(3, 5), color[r.randint(0, 7)])

# 생일 축하 문구
t.penup()
t.goto(-130, 240)
t.pencolor("#FF0000")
t.write("Happy Birthday", font=("Curlz MT", 30))

# --- [추가된 부분] 하단 문구 작성 ---
t.goto(0, -260)
t.pencolor("#888888")
t.write("AI_assist_code", align="center", font=("Arial", 10, "normal"))
# -----------------------------------

t.hideturtle()
t.done()
