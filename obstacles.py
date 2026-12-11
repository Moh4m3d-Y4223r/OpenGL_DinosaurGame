import random
from OpenGL.GL import *
import config
from dino import draw_rectangle

obstacles = []
next_spawn_gap = 350


def reset_obstacles():
    global obstacles, next_spawn_gap
    obstacles.clear()
    next_spawn_gap = random.randint(config.SPAWN_MIN_GAP, config.SPAWN_MAX_GAP)


def spawn_obstacle():
    obs_type = random.choice(["ground", "flying_duck", "flying_high"])

    if obs_type == "ground":
        obstacles.append({
            "x": float(config.WIDTH),
            "y": float(config.GROUND_Y),
            "w": config.GROUND_OBS_W,
            "h": config.GROUND_OBS_H,
            "color": (0.2, 0.85, 0.35),  # أخضر للعقبة الأرضية
        })
    elif obs_type == "flying_duck":
        obstacles.append({
            "x": float(config.WIDTH),
            "y": float(config.FLYING_OBS_DUCK_Y),
            "w": config.FLYING_OBS_W,
            "h": config.FLYING_OBS_H,
            "color": (0.95, 0.45, 0.25),  # برتقالي للعقبة الطائرة (Duck يمر تحتها)
        })
    else:
        obstacles.append({
            "x": float(config.WIDTH),
            "y": float(config.FLYING_OBS_HIGH_Y),
            "w": config.FLYING_OBS_W,
            "h": config.FLYING_OBS_H,
            "color": (0.95, 0.8, 0.2),    # أصفر للعقبة الطائرة المرتفعة
        })


def update(speed, dt=0.016, game_over=False):
    global next_spawn_gap

    if game_over:
        return

    if not obstacles or (config.WIDTH - obstacles[-1]["x"]) >= next_spawn_gap:
        spawn_obstacle()
        next_spawn_gap = random.randint(config.SPAWN_MIN_GAP, config.SPAWN_MAX_GAP)

    for obs in obstacles:
        obs["x"] -= speed * dt

    # إزالة العقبات عند خروجها من الشاشة
    obstacles[:] = [obs for obs in obstacles if (obs["x"] + obs["w"]) >= 0 and obs["x"] >= -obs["w"]]


def draw_obstacles():
    for obs in obstacles:
        glColor3f(*obs["color"])
        draw_rectangle(obs["x"], obs["y"], obs["w"], obs["h"])