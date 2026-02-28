import tkinter as tk
import math
import random
from email.policy import default

root = tk.Tk()
root.title("Real Snake")

canvas = tk.Canvas(root, width=1000, height=600, bg="black")
canvas.pack()

label = tk.Label(root, text="Level 1")
label.pack()

timeLabel = tk.Label(root, text="Time: 0")
timeLabel.pack()

segment_size = 10
num_segments = 30
segment_spacing = 12

mouse_x, mouse_y = 400, 300

configs = {
    "level1config": {"seconds": 15, "max_speed": 5},
    "level2config": {"seconds": 30, "max_speed": 8},
    "level3config": {"seconds": 60, "max_speed": 10},
    "level4config": {"seconds": 90, "max_speed": 15},
    "level5config": {"seconds": 120, "max_speed": 20},
    "level6config": {"seconds": 200, "max_speed": 30},
    "level7config": {"seconds": 300, "max_speed": 45},
    "level8config": {"seconds": 450, "max_speed": 60},
    "level9config": {"seconds": 700, "max_speed": 80},
    "level10config": {"seconds": 1000, "max_speed": 100},
}

level = 0
seconds = 0
max_speed = 5
game_over = False

timer_job  = None

def move_mouse(event):
    global mouse_x, mouse_y
    mouse_x, mouse_y = event.x, event.y

canvas.bind("<Motion>", move_mouse)

def make_snake(cx=400, cy=300):
    return [(cx, cy) for _ in range(num_segments)]

snake = make_snake()

segments = []
for _ in range(num_segments):
    seg = canvas.create_oval(0, 0, segment_size, segment_size, fill="lime")
    segments.append(seg)

def update():
    global snake

    if not game_over:
        new_snake = []

        head_x, head_y = snake[0]
        dx = mouse_x - head_x
        dy = mouse_y - head_y
        dist = math.hypot(dx, dy)

        if dist > 0:
            dx /= dist
            dy /= dist

        head_x += dx * min(max_speed, dist)
        head_y += dy * min(max_speed, dist)
        new_snake.append((head_x, head_y))

        for i in range(1, len(snake)):
            prev_x, prev_y = new_snake[i - 1]
            cur_x,  cur_y  = snake[i]

            dx = cur_x - prev_x
            dy = cur_y - prev_y
            dist = math.hypot(dx, dy) or 0.0001

            dx /= dist
            dy /= dist

            new_snake.append((prev_x + dx * segment_spacing,
                              prev_y + dy * segment_spacing))

        snake = new_snake

        for i, (x, y) in enumerate(snake):
            canvas.coords(segments[i], x, y,
                          x + segment_size, y + segment_size)

        check_catch()

    root.after(16, update)

def check_catch():
    global level
    head_x, head_y = snake[0]
    dist = math.hypot(mouse_x - head_x, mouse_y - head_y)
    if dist < 10:
        level = 1
        restart_level()
def restart_level():
    global snake, seconds, timer_job, max_speed

    if timer_job is not None:
        root.after_cancel(timer_job)


    snake = make_snake(400, 300)

    key = f"level{level}config"
    if key not in configs:
        return

    max_speed = configs[key]["max_speed"]
    seconds = configs[key]["seconds"]
    label["text"]     = f"Level {level} (retry)"
    timeLabel["text"] = f"Time: {seconds}"
    timer_tick()

def timer_tick():
    global seconds, timer_job, game_over

    if game_over:
        return

    seconds -= 1
    timeLabel["text"] = f"Time: {seconds}"

    if seconds <= 0:
        next_key = f"level{level + 1}config"
        if next_key in configs:
            start()
        else:
            game_over = True
            label["text"] = "YOU WIN 🎉"
        return

    timer_job = root.after(1000, timer_tick)


def start():
    global level, seconds, max_speed, game_over, timer_job

    level += 1
    game_over = False

    if timer_job is not None:
        root.after_cancel(timer_job)

    key = f"level{level}config"
    if key not in configs:
        label["text"] = "NO MORE LEVELS"
        return

    config    = configs[key]
    seconds   = config["seconds"]
    max_speed = config["max_speed"]

    label["text"]     = f"Level {level}"
    timeLabel["text"] = f"Time: {seconds}"

    timer_tick()


start()
update()
root.mainloop()