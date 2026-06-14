import pygame
import random
import math
from typing import List

import echobloom.config as config
from echobloom.data_models import Bloom, Particle
from echobloom.utils import hsv_to_rgb, get_random_color_in_range

class Visualizer:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.blooms: List[Bloom] = []
        self.background_color = (0, 0, 0)
        self.current_time = 0.0
        self.color_palette = config.COLOR_PALETTES[config.DEFAULT_PALETTE]

    def add_bloom(self, x: float, y: float, amplitude: float):
        if len(self.blooms) >= config.MAX_BLOOMS:
            return

        initial_radius = 10 + amplitude * 100  # Scale radius with amplitude
        hsv_color = get_random_color_in_range(self.color_palette)
        new_bloom = Bloom(x, y, initial_radius, hsv_color, self.current_time)
        self.blooms.append(new_bloom)

        # Add some initial particles to the bloom
        num_particles = int(amplitude * config.MAX_PARTICLES_PER_BLOOM)
        for _ in range(num_particles):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 150)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            particle_size = random.uniform(2, 8)
            particle_lifetime = random.uniform(0.5, config.PARTICLE_LIFETIME)
            particle_color = hsv_color # Particles inherit bloom color
            particle = Particle(x, y, particle_size, particle_color, (vx, vy), particle_lifetime)
            new_bloom.add_particle(particle)

    def update(self, dt: float, audio_amplitude: float):
        self.current_time += dt
        
        # Update existing blooms and remove dead ones
        for bloom in self.blooms:
            bloom.update(dt, self.current_time)
        self.blooms = [b for b in self.blooms if b.is_alive()]

        # Add new blooms based on audio input (can be tuned)
        if audio_amplitude > 0.01: # Threshold to avoid constant small blooms
            num_new_blooms = int(audio_amplitude * 5) # Number of blooms based on amplitude
            for _ in range(num_new_blooms):
                x = random.uniform(0, self.width)
                y = random.uniform(0, self.height)
                self.add_bloom(x, y, audio_amplitude)

    def draw(self, screen: pygame.Surface):
        screen.fill(self.background_color)

        for bloom in self.blooms:
            if bloom.radius > 1:
                # Draw bloom core (optional, could be just particles)
                # rgb_color = hsv_to_rgb(*bloom.get_hsv_color())
                # pygame.draw.circle(screen, rgb_color, (int(bloom.x), int(bloom.y)), int(bloom.radius))
                pass # Let particles define the visual

            # Draw particles
            for particle in bloom.particles:
                if particle.size > 0:
                    rgb_color = hsv_to_rgb(*particle.color)
                    pygame.draw.circle(screen, rgb_color, (int(particle.x), int(particle.y)), int(particle.size))

        pygame.display.flip()
