import random
import math
from typing import List, Tuple

class Particle:
    def __init__(self, x: float, y: float, size: float, color: Tuple[float, float, float], velocity: Tuple[float, float], lifetime: float):
        self.x = x
        self.y = y
        self.initial_size = size
        self.size = size
        self.color = color  # HSV color
        self.velocity = velocity
        self.lifetime = lifetime
        self.time_alive = 0.0

    def update(self, dt: float):
        self.x += self.velocity[0] * dt
        self.y += self.velocity[1] * dt
        self.time_alive += dt
        progress = min(1.0, self.time_alive / self.lifetime)
        self.size = self.initial_size * (1.0 - progress)
        # Optional: Fade color or change hue over time

    def is_alive(self) -> bool:
        return self.time_alive < self.lifetime

class Bloom:
    def __init__(self, x: float, y: float, initial_radius: float, color: Tuple[float, float, float], timestamp: float):
        self.x = x
        self.y = y
        self.initial_radius = initial_radius
        self.radius = initial_radius
        self.color = color  # HSV color
        self.particles: List[Particle] = []
        self.timestamp = timestamp
        self.lifetime = 5.0  # Default lifetime
        self.creation_time = timestamp

    def update(self, dt: float, current_time: float):
        self.time_alive = current_time - self.creation_time
        progress = min(1.0, self.time_alive / self.lifetime)
        self.radius = self.initial_radius * (1.0 - progress)

        for particle in self.particles:
            particle.update(dt)
        self.particles = [p for p in self.particles if p.is_alive()]

    def is_alive(self) -> bool:
        return self.time_alive < self.lifetime

    def add_particle(self, particle: Particle):
        self.particles.append(particle)

    def get_hsv_color(self) -> Tuple[float, float, float]:
        return self.color
