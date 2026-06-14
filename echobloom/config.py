import os

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
MAX_BLOOMS = 200
MAX_PARTICLES_PER_BLOOM = 100
BLOOM_LIFETIME = 5.0
PARTICLE_LIFETIME = 2.0
AUDIO_SAMPLE_RATE = 44100
AUDIO_BUFFER_SIZE = 1024

# Color palettes (HSV ranges)
COLOR_PALETTES = {
    "default": [(0.0, 1.0, 1.0), (0.2, 1.0, 1.0)],  # Red to Yellow
    "cool": [(0.6, 1.0, 1.0), (0.8, 1.0, 1.0)],   # Blue to Purple
    "warm": [(0.05, 1.0, 1.0), (0.15, 1.0, 1.0)], # Orange to Yellow
    "vibrant": [(0.3, 1.0, 1.0), (0.7, 1.0, 1.0)], # Green to Blue
}

DEFAULT_PALETTE = "default"

# Ensure Pygame is initialized
try:
    import pygame
    pygame.init()
except ImportError:
    print("Pygame not found. Please install it: pip install pygame")
    exit(1)

# Ensure PyAudio is initialized
try:
    import pyaudio
except ImportError:
    print("PyAudio not found. Please install it: pip install PyAudio")
    exit(1)
