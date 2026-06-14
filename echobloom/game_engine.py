import pygame
import sys
import time

import echobloom.config as config
from echobloom.visualizer import Visualizer
from echobloom.audio_handler import AudioHandler

class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pygame.display.set_caption("EchoBloom")
        self.clock = pygame.time.Clock()
        
        self.visualizer = Visualizer(config.WINDOW_WIDTH, config.WINDOW_HEIGHT)
        self.audio_handler = AudioHandler(self.visualizer.add_bloom)
        self.running = False
        self.last_frame_time = time.time()

    def run(self):
        self.running = True
        self.audio_handler.start()
        if not self.audio_handler.is_active():
            print("Failed to start audio. Exiting.")
            self.running = False
            return

        while self.running:
            dt = time.time() - self.last_frame_time
            self.last_frame_time = time.time()
            
            self.handle_input()
            self.update(dt)
            self.render()
            self.clock.tick(60) # Limit frame rate

        self.shutdown()

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

    def update(self, dt: float):
        # The audio callback handles adding blooms, but we need to pass the latest amplitude
        # to the visualizer for general updates (like bloom decay)
        # For simplicity, we'll just pass a dummy value or the last known amplitude if needed.
        # A better approach might involve the AudioHandler providing the latest amplitude.
        # For now, let's assume the visualizer can manage its own time-based updates.
        self.visualizer.update(dt, 0.0) # Pass 0.0 for amplitude here, as blooms are added via callback

    def render(self):
        self.visualizer.draw(self.screen)

    def shutdown(self):
        self.audio_handler.stop()
        pygame.quit()
        sys.exit()
