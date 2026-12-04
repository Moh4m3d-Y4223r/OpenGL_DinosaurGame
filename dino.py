from OpenGL.GL import * 
import config
#Draw rectangle
def draw_rectangle(x, y, width, height):

    glBegin(GL_QUADS)

    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)

    glEnd()

# Draw the dinosaur
def draw_dino(x, y):

    # Dinosaur body
    glColor3f(0.2, 0.8, 0.3)
    draw_rectangle(x + 5, y + 15, 43, 27)

    # Dinosaur head
    draw_rectangle(x + 32, y + 35, 25, 23)

    # Dinosaur snout
    draw_rectangle(x + 48, y + 39, 17, 13)

    # Dinosaur tail
    glBegin(GL_TRIANGLES)

    glVertex2f(x + 5, y + 35)
    glVertex2f(x - 12, y + 48)
    glVertex2f(x + 5, y + 20)

    glEnd()
    # Dinosaur legs
    glColor3f(0.15, 0.65, 0.25)

    draw_rectangle(x + 12, y, 10, 20)
    draw_rectangle(x + 36, y, 10, 20)

    # Dinosaur eye
    glColor3f(0.0, 0.0, 0.0)
    draw_rectangle(x + 49, y + 49, 4, 4)