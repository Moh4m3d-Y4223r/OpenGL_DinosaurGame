from OpenGL.GLUT import *
from OpenGL.GLU import *
from OpenGL.GL import *
import time

## the files in this project
import config
import game
import dino, obstacles, ground, ui


is_ducking = False
is_jumping = False

jump_y = 0
jump_speed = 12
gravity = 0.5
DT = 0.016


# ==============================
# 1. Input & Update Callbacks
# ==============================
def keyboard(key, x, y):
    global is_ducking, is_jumping, jump_y, jump_speed

    key = key.decode("utf-8", errors="ignore")

    if key == " " and not game.game_over:
        if not is_jumping and not is_ducking:
            is_jumping = True
            jump_speed = 12

    elif key in ("r", "R") and game.game_over:
        is_ducking = False
        is_jumping = False
        jump_y = 0
        jump_speed = 12
        game.reset()

    glutPostRedisplay()


def special(key, x, y):
    global is_ducking, is_jumping, jump_speed
    if game.game_over:
        return

    if key == GLUT_KEY_DOWN:
        is_ducking = True
        glutPostRedisplay()
    if key == GLUT_KEY_UP:
        if not is_jumping and not is_ducking:
            is_jumping = True
            jump_speed = 12


def special_up(key, x, y):
    global is_ducking
    if key == GLUT_KEY_DOWN:
        is_ducking = False
        glutPostRedisplay()


def update(value):
    global jump_y, jump_speed, is_jumping

    if not game.game_over:
        if is_jumping:
            jump_y += jump_speed
            jump_speed -= gravity

            if jump_y <= 0:  # reaches the ground
                jump_y = 0
                jump_speed = 12
                is_jumping = False

        game.update(jump_y, is_ducking, dt=DT)

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    ground.draw_ground()
    obstacles.draw_obstacles()
    dino.draw_dino(config.DINO_X, config.DINO_Y + jump_y, is_ducking)
    ui.draw_ui(game.score, game.game_over)

    glutSwapBuffers()


# ==============================
# 2. OpenGL Initialization
# ==============================
def initialize():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(config.WIDTH, config.HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Dino Game")
    glClearColor(0.05, 0.08, 0.15, 1.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, config.WIDTH, 0, config.HEIGHT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    game.reset()


# ==============================
# 3. Main Function
# ==============================
def main():
    initialize()

    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special)
    glutSpecialUpFunc(special_up)
    glutTimerFunc(16, update, 0)
    glutMainLoop()


if __name__ == "__main__":
    main()