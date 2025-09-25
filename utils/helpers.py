import pygame
import math

def format_number(num):
    """Formata números grandes de forma legível"""
    if num < 1000:
        return str(int(num))
    elif num < 1000000:
        return f"{num/1000:.1f}K"
    elif num < 1000000000:
        return f"{num/1000000:.1f}M"
    else:
        return f"{num/1000000000:.1f}B"

def draw_multiline_text(surface, text, pos, font, color, max_width):
    """Desenha texto multilinha com quebra automática"""
    words = text.split(' ')
    lines = []
    current_line = ""
    
    for word in words:
        test_line = current_line + word + " " if current_line else word + " "
        test_surface = font.render(test_line, True, color)
        
        if test_surface.get_width() <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line.strip())
                current_line = word + " "
            else:
                lines.append(word)
    
    if current_line:
        lines.append(current_line.strip())
    
    y_offset = 0
    for line in lines:
        line_surface = font.render(line, True, color)
        surface.blit(line_surface, (pos[0], pos[1] + y_offset))
        y_offset += font.get_height()
    
    return y_offset

def ease_in_out_cubic(t):
    """Função de easing cúbica para animações suaves"""
    if t < 0.5:
        return 4 * t * t * t
    else:
        return 1 - pow(-2 * t + 2, 3) / 2

def lerp(a, b, t):
    """Interpolação linear entre dois valores"""
    return a + (b - a) * t

def distance(pos1, pos2):
    """Calcula a distância entre dois pontos"""
    return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)

def clamp(value, min_value, max_value):
    """Limita um valor entre min e max"""
    return max(min_value, min(value, max_value))

def normalize_angle(angle):
    """Normaliza um ângulo para estar entre 0 e 360 graus"""
    while angle < 0:
        angle += 360
    while angle >= 360:
        angle -= 360
    return angle