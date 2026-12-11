import config
import obstacles

score = 0
speed = config.BASE_SPEED
game_over = False


def check_collision(jump_y, is_ducking):
    dino_x = config.DINO_X
    dino_y = config.DINO_Y + jump_y
    dino_w = config.DINO_DUCK_W if is_ducking else config.DINO_W
    dino_h = config.DINO_DUCK_H if is_ducking else config.DINO_H

    dino_h = config.DINO_DUCK_H if is_ducking else config.DINO_H
    for obs in obstacles.obstacles:
        overlap_x = (dino_x < obs["x"] + obs["w"]) and (dino_x + dino_w > obs["x"])
        overlap_y = (dino_y < obs["y"] + obs["h"]) and (dino_y + dino_h > obs["y"])
        if overlap_x and overlap_y:
            return True

    return False


def update(jump_y, is_ducking, dt=0.016):
    global score, speed, game_over

    if game_over:
        return

    obstacles.update(speed, dt=dt, game_over=game_over)

    if check_collision(jump_y, is_ducking):
        game_over = True
        return

    score += 1
    if speed < config.MAX_SPEED:
        speed = min(config.MAX_SPEED, speed + config.ACCEL * dt)


def reset():
    global score, speed, game_over
    score = 0
    speed = config.BASE_SPEED
    game_over = False
    obstacles.reset_obstacles()