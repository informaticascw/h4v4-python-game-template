#
# BREAKOUT GAME 
#

import pygame, time
import math
import struct

#
# definitions 
#

FPS = 30 # Frames Per Second
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
BALL_WIDTH = 16
BALL_HEIGHT = 16

ball_x = 0
ball_speed_x = 6

# Audio settings
SAMPLE_RATE = 22050
BOUNCE_SOUND_DURATION = 0.1  # Duration in seconds

#
# init game
#

pygame.init()
sound_available = False
try:
    pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=2, buffer=256)
    sound_available = True
except:
    print("Warning: Audio not available on this system")

font = pygame.font.Font('PressStart2P-Regular.ttf', 24)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN | pygame.SCALED)
fps_clock = pygame.time.Clock()

#
# create bounce sound
#

def create_bounce_sound():
    """Generate a simple pling sound for ball bounce"""
    num_samples = int(SAMPLE_RATE * BOUNCE_SOUND_DURATION)
    sound_data = bytearray()
    
    for i in range(num_samples):
        # Create a frequency sweep (pitch glide up) for a "pling" effect
        t = i / SAMPLE_RATE
        progress = i / num_samples
        
        # Frequency sweep from 800 Hz to 1200 Hz
        frequency = 800 + (1200 - 800) * progress
        
        # Generate sine wave with envelope (fade in and out)
        amplitude = math.sin(math.pi * progress)
        sample = amplitude * math.sin(2 * math.pi * frequency * t)
        
        # Convert to 16-bit audio
        sample_int = int(sample * 32767)
        sample_int = max(-32768, min(32767, sample_int))
        
        # Add stereo (2 channels, 2 bytes each)
        sound_data.extend(struct.pack('<h', sample_int))
        sound_data.extend(struct.pack('<h', sample_int))
    
    return pygame.mixer.Sound(buffer=bytes(sound_data))

try:
    bounce_sound = create_bounce_sound()
except:
    bounce_sound = None

#
# read images
#

spritesheet = pygame.image.load('Breakout_Tile_Free.png').convert_alpha()   

ball_img = pygame.Surface((64, 64), pygame.SRCALPHA)  
ball_img.blit(spritesheet, (0, 0), (1403, 652, 64, 64))   
ball_img = pygame.transform.scale(ball_img, (BALL_WIDTH, BALL_HEIGHT))  

#
# game loop
#

print('mygame is running')
running = True
while running:
    #
    # read events
    # 
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:  
            running = False 
    keys = pygame.key.get_pressed() 
            
    # 
    # move everything
    #

    # move ball
    ball_x = ball_x + ball_speed_x

    # bounce ball
    if ball_x < 0 : 
      ball_speed_x = abs(ball_speed_x)
      if sound_available:
        bounce_sound.play()
    if ball_x + BALL_WIDTH > SCREEN_WIDTH: 
      ball_speed_x = abs(ball_speed_x) * -1
      if sound_available:
        bounce_sound.play() 

    # 
    # handle collisions
    #
    
    # 
    # draw everything
    #

    # clear screen
    screen.fill('black') 

    # draw ball
    screen.blit(ball_img, (ball_x, 0))
    
    # show screen
    pygame.display.flip() 

    # 
    # wait until next frame
    #

    fps_clock.tick(FPS) # Sleep the remaining time of this frame

print('mygame stopt running')
