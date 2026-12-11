from OpenGL.GL import *
from OpenGL.GLUT import *
import config


def draw_text(x, y, text, color=(1.0, 1.0, 1.0)):
    glColor3f(*color)
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))


def draw_ui(score, game_over):
    # Score Number
    draw_text(config.WIDTH - 150, config.HEIGHT - 30, f"Score: {score}")

    # Game Over Message
    if game_over:
        draw_text(
            config.WIDTH // 2 - 140,
            config.HEIGHT // 2 + 10,
            "GAME OVER - Press R to Restart",
            color=(1.0, 0.35, 0.35),
        )