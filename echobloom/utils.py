import random
import math
from typing import Tuple

def hsv_to_rgb(h: float, s: float, v: float) -> Tuple[int, int, int]:
    if s == 0.0:
        return int(v * 255), int(v * 255), int(v * 255)
    
    i = math.floor(h * 6)
    f = (h * 6) - i
    p = v * (1 - s)
    q = v * (1 - f * s)
    t = v * (1 - (1 - f) * s)
    
    i = int(i) % 6
    
    if i == 0: r, g, b = v, t, p
    elif i == 1: r, g, b = q, v, p
    elif i == 2: r, g, b = p, v, t
    elif i == 3: r, g, b = p, q, v
    elif i == 4: r, g, b = t, p, v
    else: r, g, b = v, p, q
    
    return int(r * 255), int(g * 255), int(b * 255)

def get_random_color_in_range(hsv_range: Tuple[Tuple[float, float, float], Tuple[float, float, float]]) -> Tuple[float, float, float]:
    (h_min, s_min, v_min), (h_max, s_max, v_max) = hsv_range
    h = random.uniform(h_min, h_max)
    s = random.uniform(s_min, s_max)
    v = random.uniform(v_min, v_max)
    return h, s, v

def normalize_audio_value(value: float, max_val: float = 0.5) -> float:
    # Normalize audio amplitude to a range, e.g., 0 to 1
    normalized = abs(value) / max_val
    return max(0.0, min(1.0, normalized))
