## This file will contain your game configuration:
#  global values that control the screen, physics, dinosaur dimensions, speed, and game states.
# N\OTE  naming the  var all in uppercase is Constant in python


##    Game settings 
WIDTH, HEIGHT = 800, 400   # WINDOWS SCREEN IN PIXELS width and height 
GROUND_Y = 80  #the ground y axsis          

#           Game speed  
BASE_SPEED = 200.0         
MAX_SPEED = 800.0         
ACCEL = 10.0            # speed gained per second

#     ## Dino settings 
# Sprite  configuration 
DINO_X = 100
DINO_Y = GROUND_Y
DINO_W, DINO_H = 45,45
DINO_DUCK_H = 25
DINO_DUCK_W = 60


## obstecls settings 
# ...