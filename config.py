## This file will contain your game configuration:
#  global values that control the screen, physics, dinosaur dimensions, speed, and game states.
# N\OTE  naming the  var all in uppercase is Constant in python


##    Game settings 
WIDTH, HEIGHT = 800, 400   # WINDOWS SCREEN IN PIXELS width and height 
GROUND_Y = 80 #make it start in the 0,0 as standard okay  dino in ground and obstecls can be tree as the main game or angry cloud and we walk under it           

# GRAVITY = -2200.0          
# JUMP_V = 800.0       let's do that when needed not now to understand the flow of the game .
#           Game speed
BASE_SPEED = 200.0         
MAX_SPEED = 800.0         
ACCEL = 10.0            # speed gained per second

#     ## Dino settings 
# Dino configuration but let 'em now we will return back when needed 
DINO_X = 100
DINO_Y = GROUND_Y
DINO_W, DINO_H = 44, 60
DINO_DUCK_H = 30

MENU, PLAYING, PAUSED, WIN, LOSE = range(5)

## obstecls settings 