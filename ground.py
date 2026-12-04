from OpenGL.GL import * 
import config 

def draw_ground():
     # Set ground color
     
    #glColor3f(0.3, 0.8, 0.3)
    glColor3f(1,1,1)
     # Start drawing lines
    glBegin(GL_LINES)
    glVertex2f(0, config.GROUND_Y) 
    # Ending point
    glVertex2f(config.WIDTH, config.GROUND_Y) 

    # Finish drawing
    glEnd()