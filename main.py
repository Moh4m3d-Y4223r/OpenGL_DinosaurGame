
from OpenGL.GLUT import *
from OpenGL.GLU import *
from OpenGL.GL import *
import time 
## the files in this project 
import config
import game
import dino , obstacles , ground  


# ==============================
# 1. Global Variables
# ==============================


# ==============================
# 2. Display Function
# ==============================

def display():
    
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    # Drawing code will come here
    ground.draw_ground()
    dino.draw_dino(config.DINO_X, config.DINO_Y)
    glutSwapBuffers()


# ==============================
# 3. OpenGL Initialization
# ==============================

def initialize():

    glutInit()

    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB) # Double for motion use two buffers vs single only one prefered in static graphs

    glutInitWindowSize(config.WIDTH, config.HEIGHT)

    glutInitWindowPosition(100, 100)

    glutCreateWindow(b"Dino Game")
    glClearColor(0.05, 0.08, 0.15, 1.0)
    # Background color


    # 2D Coordinate System
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluOrtho2D(0, config.WIDTH, 0, config.HEIGHT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


# ==============================
# 4. Main Function
# ==============================

def main():

    initialize()

    glutDisplayFunc(display)

    glutMainLoop()


# ==============================
# Program Entry Point
# ==============================

if __name__ == "__main__":
    main()






# game = g.Game()
# last = time.perf_counter()

# def display():
#     glClearColor(0.05, 0.08, 0.15, 1) #color of the game 
#     glClear(GL_COLOR_BUFFER_BIT)
#     glLoadIdentity()
#     r.draw_ground(game.t * game.speed)
#     for o in game.obstacles:
#         r.draw_obstacle(o, game.t)
#     d = game.dino
#     r.draw_dino(d.x, d.y, d.ducking, game.t)
#     r.draw_text(20, H - 30, f"Score: {int(game.score)}   Speed: {int(game.speed)}")
#     if game.state == LOSE:
#         r.draw_text(W / 2 - 110, H / 2, "CONNECTION LOST - press R")
#     glutSwapBuffers()

# def update(_):
#     global last
#     now = time.perf_counter()
#     dt = min(now - last, 0.05)       # clamp to avoid jumps after lag
#     last = now
#     game.update(dt)
#     glutPostRedisplay()
#     glutTimerFunc(16, update, 0)

# def keyboard(key, x, y):
#     if key == b" ":
#         if game.state == MENU: game.reset()
#         else: game.dino.jump()
#     elif key in (b"r", b"R"): game.reset()
#     elif key in (b"p", b"P"):
#         if game.state == PLAYING: game.state = PAUSED
#         elif game.state == PAUSED: game.state = PLAYING
#     elif key == b"\x1b": glutLeaveMainLoop()

# def special(key, x, y):
#     if key == GLUT_KEY_UP: game.dino.jump()
#     elif key == GLUT_KEY_DOWN: game.dino.ducking = True

# def special_up(key, x, y):
#     if key == GLUT_KEY_DOWN: game.dino.ducking = False

# def main():
#     glutInit()
#     glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
#     glutInitWindowSize(WIDTH, HEIGHT)
#     glutCreateWindow(b"Net Runner Dino")
#     glMatrixMode(GL_PROJECTION); glLoadIdentity()
#     gluOrtho2D(0, WIDTH, 0, HEIGHT)
#     glMatrixMode(GL_MODELVIEW)
#     glutIgnoreKeyRepeat(1)
#     glutDisplayFunc(display)
#     glutKeyboardFunc(keyboard)
#     glutSpecialFunc(special)
#     glutSpecialUpFunc(special_up)
#     glutTimerFunc(16, update, 0)
#     glutMainLoop()

# if __name__ == "__main__":
#     main()