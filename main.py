
from OpenGL.GLUT import *
from OpenGL.GLU import *
from OpenGL.GL import *
import time 
## the files in this project 
import config
import game
import dino , obstacles , ground  


is_ducking = False 
is_jumping = False

jump_y = 0
jump_speed = 12
gravity = 0.5
# ==============================
# 1. Global Variables
# ==============================


# ==============================
# 2. Display Function
# ==============================
def keyboard(key, x, y):
    global is_ducking,is_jumping,jump_speed

    key = key.decode("utf-8")

    if key == ' ':
        if not is_jumping and not is_ducking:
            is_jumping = True
            jump_speed = 12

    glutPostRedisplay()
# down arrow 
def special(key, x, y):
    global is_ducking,is_jumping,jump_speed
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
        glutPostRedisplay() #refresh screen 

def update(value):

    global jump_y, jump_speed, is_jumping

    if is_jumping:

        jump_y += jump_speed
        jump_speed -= gravity

        if jump_y <= 0:  #reaches the ground 
            jump_y = 0
            jump_speed = 12
            is_jumping = False

    glutPostRedisplay()

    glutTimerFunc(16, update, 0)


def display():
    
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    # Drawing code will come here
    ground.draw_ground()
    dino.draw_dino(config.DINO_X, config.DINO_Y+ jump_y ,is_ducking)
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
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special)
    glutSpecialUpFunc(special_up)
    glutTimerFunc(16, update, 0)
    glutMainLoop()


# ==============================
# Program Entry Point
# ==============================

if __name__ == "__main__":
    main()


