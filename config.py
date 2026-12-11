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

## Abou Ismail
## obstecls settings
GROUND_OBS_W, GROUND_OBS_H = 30, 50
FLYING_OBS_W, FLYING_OBS_H = 45, 25

# ارتفاع العقبة الطائرة اللي المنبطح (ارتفاعه 25) يمر من تحتها والواقف (ارتفاعه 45) يصطدم بها
FLYING_OBS_DUCK_Y = GROUND_Y + 35
# ارتفاع العقبة الطائرة الأعلى (للتحليق/القفز)
FLYING_OBS_HIGH_Y = GROUND_Y + 65

SPAWN_MIN_GAP = 280
SPAWN_MAX_GAP = 480