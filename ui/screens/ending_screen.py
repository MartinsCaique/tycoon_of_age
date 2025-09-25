import pygame
from ui.base_screen import BaseScreen
from ui.components.button import Button
from utils.constants import *
from utils.helpers import format_number

class EndingScreen(BaseScreen):
    def __init__(self, screen, ui_manager, game_state):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.game_state = game_state
        
        # Botões
        self.continue_button = Button(
            BUTTONS["continue_ending"],
            "Próxima Era",
            self.advance_era,
            FONT_MEDIUM,
            GOLD
        )
        
        self.restart_button = Button(
            pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 160, 200, 50),
            "Reiniciar Jogo",
            self.restart_game,
            FONT_MEDIUM,
            RED
        )
    
    def advance_era(self):
        """Avança para a próxima era"""
        # TODO: Implementar transição entre eras
        # Por enquanto, volta para o jogo
        if self.game_state.advance_to_next_era():
            # Se a transição foi bem-sucedida, volta para a tela de jogo
            self.ui_manager.change_screen("game")
        # Se advance_to_next_era retornar False, significa que o jogo acabou.
        # O próprio GameState já terá mudado a tela para "ending" ou outra tela final.
    
    def restart_game(self):
        """Reinicia o jogo"""
        # Reset do estado do jogo
        self.game_state.bones = 0
        self.game_state.pernil = 0
        self.game_state.auto_bones_per_second = 0
        
        # Reset dos itens da loja
        shop_items = self.game_state.current_era.get_shop_items()
        for item_key in shop_items:
            shop_items[item_key]["owned"] = 0
        
        # Volta para a introdução
        self.ui_manager.change_screen("intro")
    
    def handle_event(self, event):
        self.continue_button.handle_event(event)
        self.restart_button.handle_event(event)
    
    def update(self, dt):
        pass
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Background gradient (simulado)
        for y in range(SCREEN_HEIGHT):
            color_intensity = int(50 * (1 - y / SCREEN_HEIGHT))
            color = (color_intensity, color_intensity, color_intensity + 20)
            pygame.draw.line(self.screen, color, (0, y), (SCREEN_WIDTH, y))
        
        # Título de parabéns
        title_text = FONT_LARGE.render("PARABÉNS!", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title_text, title_rect)
        
        # Subtítulo
        subtitle_text = FONT_MEDIUM.render("Você completou a Era Pré-Histórica!", True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Estatísticas do jogador
        self.draw_statistics()
        
        # Descrição da próxima era
        self.draw_next_era_preview()
        
        # Botões
        self.continue_button.draw(self.screen)
        self.restart_button.draw(self.screen)
    
    def draw_statistics(self):
        """Desenha as estatísticas do jogador"""
        stats_y = 200
        
        # Título das estatísticas
        stats_title = FONT_MEDIUM.render("Suas Conquistas:", True, GREEN)
        stats_title_rect = stats_title.get_rect(center=(SCREEN_WIDTH // 2, stats_y))
        self.screen.blit(stats_title, stats_title_rect)
        
        stats_y += 40
        
        # Lista de estatísticas
        stats = [
            f"Ossos coletados: {format_number(self.game_state.bones)}",
            f"Pernis obtidos: {self.game_state.pernil}",
            f"Produção automática: {self.game_state.auto_bones_per_second:.1f}/seg"
        ]
        
        # Conta itens comprados
        shop_items = self.game_state.current_era.get_shop_items()
        total_items = sum(item["owned"] for item in shop_items.values())
        stats.append(f"Itens comprados: {total_items}")
        
        for stat in stats:
            stat_text = FONT_SMALL.render(stat, True, WHITE)
            stat_rect = stat_text.get_rect(center=(SCREEN_WIDTH // 2, stats_y))
            self.screen.blit(stat_text, stat_rect)
            stats_y += 25
    
    def draw_next_era_preview(self):
        """Desenha preview da próxima era"""
        preview_y = 380
        
        # Título
        preview_title = FONT_MEDIUM.render("Próxima Era: Antigo Egito", True, GOLD)
        preview_title_rect = preview_title.get_rect(center=(SCREEN_WIDTH // 2, preview_y))
        self.screen.blit(preview_title, preview_title_rect)
        
        preview_y += 40
        
        # Descrição
        description_lines = [
            "Construa pirâmides majestosas",
            "Domestique o poder do Nilo",
            "Desvende os segredos dos faraós",
            "Novas moedas: Ouro e Papiro"
        ]
        
        for line in description_lines:
            line_text = FONT_SMALL.render(line, True, WHITE)
            line_rect = line_text.get_rect(center=(SCREEN_WIDTH // 2, preview_y))
            self.screen.blit(line_text, line_rect)
            preview_y += 22
