import pygame
import math
import time
import random
from ui.base_screen import BaseScreen
from ui.components.button import Button
from utils.constants import *
from utils.helpers import format_number

class RouletteScreen(BaseScreen):
    def __init__(self, screen, ui_manager, game_state, roulette_system):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.game_state = game_state
        self.roulette_system = roulette_system
        
        # Estado da roleta
        self.is_spinning = False
        self.spin_start_time = 0
        self.spin_duration = 3.0
        self.final_rotation = 0
        self.current_rotation = 0
        
        # Resultado
        self.result = None
        self.show_result = False
        self.result_start_time = 0
        
        # Botões
        self.back_button = Button(
            BUTTONS["back_button"],
            "Voltar",
            self.go_back,
            FONT_MEDIUM,
            GRAY
        )
        
        self.spin_button = Button(
            pygame.Rect(SCREEN_WIDTH // 2 - 75, SCREEN_HEIGHT - 120, 150, 40),
            "GIRAR",
            self.spin_roulette,
            FONT_MEDIUM,
            GREEN
        )
        
        # Configuração da roleta
        self.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        self.radius = 120
        
    def go_back(self):
        self.ui_manager.change_screen("game")
    
    def spin_roulette(self):
        """Inicia o giro da roleta"""
        if self.is_spinning or self.show_result:
            return
        
        # Verifica se a roleta está desbloqueada
        if not self.roulette_system.is_roulette_unlocked():
            return
        
        # Verifica se pode girar (tem recursos suficientes)
        if not self.roulette_system.can_spin():
            return
        
        # Consome recursos
        if not self.roulette_system.consume_spin_resources():
            return
        
        # Inicia o giro
        self.is_spinning = True
        self.spin_start_time = time.time()
        self.show_result = False
        
        # Determina o resultado
        self.result = self.roulette_system.get_random_result()
        
        # Calcula rotação final baseada no resultado
        segments = len(self.roulette_system.get_segments())
        result_index = list(self.roulette_system.get_segments().keys()).index(self.result["type"])
        target_angle = (result_index / segments) * 360
        
        # Adiciona rotações extras + ângulo aleatório para parecer natural
        extra_rotations = random.randint(3, 6) * 360
        self.final_rotation = extra_rotations + target_angle + random.randint(-15, 15)
    
    def update(self, dt):
        current_time = time.time()
        
        if self.is_spinning:
            elapsed = current_time - self.spin_start_time
            
            if elapsed >= self.spin_duration:
                # Termina o giro
                self.is_spinning = False
                self.current_rotation = self.final_rotation
                self.show_result = True
                self.result_start_time = current_time
                
                # Aplica o resultado
                self.roulette_system.apply_result(self.result)
            else:
                # Anima o giro (easing out)
                progress = elapsed / self.spin_duration
                eased_progress = 1 - (1 - progress) ** 3  # Cubic ease-out
                self.current_rotation = self.final_rotation * eased_progress
        
        elif self.show_result:
            # Auto-esconde resultado após 3 segundos
            if current_time - self.result_start_time > 3.0:
                self.show_result = False
                self.result = None
    
    def handle_event(self, event):
        if not self.is_spinning:
            self.back_button.handle_event(event)
            self.spin_button.handle_event(event)
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Header
        self.draw_roulette_header()
        
        # Roleta
        self.draw_roulette_wheel()
        
        # Botões
        self.draw_roulette_buttons()
        
        # Resultado
        if self.show_result:
            self.draw_roulette_result()
    
    def draw_roulette_header(self):
        """Desenha o cabeçalho da roleta"""
        title_text = FONT_LARGE.render("ROLETA DA SORTE", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(title_text, title_rect)
        
        # Recursos do jogador
        bones_text = f"Ossos: {format_number(self.game_state.bones)}"
        pernil_text = f"Pernis: {self.game_state.pernil}"
        
        bones_surface = FONT_SMALL.render(bones_text, True, WHITE)
        pernil_surface = FONT_SMALL.render(pernil_text, True, WHITE)
        
        self.screen.blit(bones_surface, (20, 80))
        self.screen.blit(pernil_surface, (20, 100))
        
        # Custo do giro
        if self.roulette_system.is_roulette_unlocked():
            cost_info = self.roulette_system.get_roulette_cost()
            cost_text = f"Custo: {cost_info['amount']} {cost_info['currency']}"
            cost_color = WHITE if self.roulette_system.can_spin() else RED
        else:
            cost_text = "ROLETA BLOQUEADA - Precisa de 100 ossos"
            cost_color = RED
        
        cost_surface = FONT_MEDIUM.render(cost_text, True, cost_color)
        cost_rect = cost_surface.get_rect(center=(SCREEN_WIDTH // 2, 120))
        self.screen.blit(cost_surface, cost_rect)
    
    def draw_roulette_wheel(self):
        """Desenha a roda da roleta"""
        segments = self.roulette_system.get_segments()
        num_segments = len(segments)
        
        # Desenha segmentos
        segment_keys = list(segments.keys())
        for i, segment_type in enumerate(segment_keys):
            segment = segments[segment_type]
            
            # Calcula ângulos
            start_angle = (i / num_segments) * 360 - self.current_rotation
            end_angle = ((i + 1) / num_segments) * 360 - self.current_rotation
            
            # Converte para radianos
            start_rad = math.radians(start_angle)
            end_rad = math.radians(end_angle)
            
            # Desenha segmento
            self.draw_segment(segment, start_rad, end_rad)
        
        # Círculo central
        pygame.draw.circle(self.screen, BLACK, self.center, 30)
        pygame.draw.circle(self.screen, WHITE, self.center, 30, 3)
        
        # Ponteiro
        pointer_length = self.radius + 20
        pointer_x = self.center[0]
        pointer_y = self.center[1] - pointer_length
        
        # Triângulo do ponteiro
        points = [
            (pointer_x, pointer_y),
            (pointer_x - 10, pointer_y + 20),
            (pointer_x + 10, pointer_y + 20)
        ]
        pygame.draw.polygon(self.screen, RED, points)
        pygame.draw.polygon(self.screen, WHITE, points, 2)
    
    def draw_segment(self, segment, start_rad, end_rad):
        """Desenha um segmento da roleta"""
        # Calcula pontos do arco
        points = [self.center]
        
        # Adiciona pontos do arco
        num_points = 20
        for i in range(num_points + 1):
            angle = start_rad + (end_rad - start_rad) * (i / num_points)
            x = self.center[0] + math.cos(angle) * self.radius
            y = self.center[1] + math.sin(angle) * self.radius
            points.append((x, y))
        
        # Desenha segmento
        pygame.draw.polygon(self.screen, segment["color"], points)
        pygame.draw.polygon(self.screen, WHITE, points, 2)
        
        # Texto do segmento
        mid_angle = (start_rad + end_rad) / 2
        text_x = self.center[0] + math.cos(mid_angle) * (self.radius * 0.7)
        text_y = self.center[1] + math.sin(mid_angle) * (self.radius * 0.7)
        
        text_surface = FONT_TINY.render(segment["name"], True, BLACK)
        text_rect = text_surface.get_rect(center=(text_x, text_y))
        self.screen.blit(text_surface, text_rect)
    
    def draw_roulette_buttons(self):
        """Desenha os botões da roleta"""
        self.back_button.draw(self.screen)
        
        # Verifica se a roleta está desbloqueada
        if not self.roulette_system.is_roulette_unlocked():
            self.spin_button.text = "BLOQUEADA"
            self.spin_button.color = RED
        # Atualiza texto do botão de giro
        elif self.is_spinning:
            self.spin_button.text = "GIRANDO..."
            self.spin_button.color = GRAY
        elif self.show_result:
            self.spin_button.text = "AGUARDE..."
            self.spin_button.color = GRAY
        elif not self.roulette_system.can_spin():
            cost_info = self.roulette_system.get_roulette_cost()
            if cost_info["currency"] == "pernil":
                self.spin_button.text = f"FALTAM {cost_info['amount']} PERNIS"
            else:
                self.spin_button.text = "SEM RECURSOS"
            self.spin_button.color = GRAY
        else:
            cost_info = self.roulette_system.get_roulette_cost()
            self.spin_button.text = f"GIRAR ({cost_info['amount']} {cost_info['currency'].upper()})"
            self.spin_button.color = GREEN
        
        self.spin_button.draw(self.screen)
        
        # Desenha informação de desbloqueio abaixo do botão
        status_message = self.roulette_system.get_unlock_status_message()
        status_text = FONT_SMALL.render(status_message, True, WHITE)
        status_rect = status_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 70))
        self.screen.blit(status_text, status_rect)
    
    def draw_roulette_result(self):
        """Desenha o resultado da roleta"""
        if not self.result:
            return
        
        # Background semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Caixa de resultado
        result_width = 300
        result_height = 150
        result_rect = pygame.Rect(
            (SCREEN_WIDTH - result_width) // 2,
            (SCREEN_HEIGHT - result_height) // 2,
            result_width,
            result_height
        )
        
        pygame.draw.rect(self.screen, WHITE, result_rect, border_radius=10)
        pygame.draw.rect(self.screen, BLACK, result_rect, 3, border_radius=10)
        
        # Título
        title_text = FONT_MEDIUM.render("RESULTADO:", True, BLACK)
        title_rect = title_text.get_rect(center=(result_rect.centerx, result_rect.y + 30))
        self.screen.blit(title_text, title_rect)
        
        # Descrição do resultado
        desc_text = FONT_SMALL.render(self.result["description"], True, BLACK)
        desc_rect = desc_text.get_rect(center=(result_rect.centerx, result_rect.y + 60))
        self.screen.blit(desc_text, desc_rect)
        
        # Valor ganho
        if self.result.get("amount", 0) > 0:
            value_text = f"+{format_number(self.result['amount'])} {self.result.get('resource', 'ossos')}"
            value_surface = FONT_MEDIUM.render(value_text, True, GREEN)
            value_rect = value_surface.get_rect(center=(result_rect.centerx, result_rect.y + 90))
            self.screen.blit(value_surface, value_rect)
        
        # Instrução
        instruction_text = FONT_TINY.render("(Clique em qualquer lugar para continuar)", True, GRAY)
        instruction_rect = instruction_text.get_rect(center=(result_rect.centerx, result_rect.y + 120))
        self.screen.blit(instruction_text, instruction_rect)
