from OpenGL.GL import *
import config


# Draw rectangle
def draw_rectangle(x, y, width, height):

    glBegin(GL_QUADS)

    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)

    glEnd()


# Draw the character
def draw_dino(x, y, ducking = False):

    # Character body
    glColor3f(0.35, 0.75, 0.85)
    if ducking:
        draw_rectangle(x,y, 60, 25)
        # Eyes
        glColor3f(0.05, 0.08, 0.15)
        draw_rectangle(x + 15, y + 15, 4, 4)
        draw_rectangle(x + 38, y + 15, 4, 4)


#remove else when testing brother Note from meeee
    else:
       draw_rectangle(x, y, 45, 45)
       # Eyes
       glColor3f(0.05, 0.08, 0.15)
       draw_rectangle(x + 10, y + 27, 5, 5)
       draw_rectangle(x + 29, y + 27, 5, 5)

 