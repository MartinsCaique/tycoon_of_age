import pygame
import math
from ui.base_screen import BaseScreen
from ui.components.button import Button
from ui.components.progress_bar import ProgressBar
from utils.constants import *
from utils.helpers import format_number

class ShopScreen(BaseScreen):
    def __init__(self, screen, ui_manager, game_state, shop_system):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.game_state = game_state
        self.shop_system = shop_system
        
        # Controles de scroll
        self.scroll_offset = 0
        self.max_scroll = 0
        self.item_height = 90  # Reduzido
        
        # Rastreamento de era
        self.current_era_index = game_state.current_era_index
        
        # Botão de voltar (será desenhado manualmente)
        self.back_button_rect = pygame.Rect(10, 5, 50, 50)
        
        # Superfície de scroll
        self.scroll_surface = None
        self.update_scroll_surface()
        
    def go_back(self):
        self.ui_manager.change_screen("game")
    
    def on_enter(self):
        if self.current_era_index != self.game_state.current_era_index:
            self.current_era_index = self.game_state.current_era_index
            self.scroll_offset = 0
        self.update_scroll_surface()
    
    def update_scroll_surface(self):
        shop_items = self.game_state.current_era.get_shop_items()
        items_list = list(shop_items.items())
        
        total_height = len(items_list) * self.item_height + 30
        scroll_area_height = SCREEN_HEIGHT - 180
        
        if total_height > scroll_area_height:
            self.max_scroll = total_height - scroll_area_height
        else:
            self.max_scroll = 0
        
        self.scroll_surface = pygame.Surface((SCREEN_WIDTH - 40, total_height))
        self.scroll_surface.fill((12, 14, 20))
        
        y_pos = 8
        for item_key, item in items_list:
            self.draw_shop_item_on_surface(self.scroll_surface, item_key, item, y_pos)
            y_pos += self.item_height
    
    def draw_shop_item_on_surface(self, surface, item_key, item, y_pos):
        """Desenha item compacto"""
        item_rect = pygame.Rect(6, y_pos, surface.get_width() - 12, self.item_height - 8)
        
        # Status
        can_afford = self.shop_system.can_afford_item(item_key, item)
        is_unlocked = item.get("unlocked", True)
        is_max_owned = item["owned"] >= item.get("max_owned", float('inf'))
        
        # Cores
        if not is_unlocked:
            bg_color = (25, 25, 30)
            border_color = (50, 50, 60)
            text_color = (130, 130, 140)
        elif is_max_owned:
            bg_color = (15, 38, 25)
            border_color = (40, 120, 70)
            text_color = (200, 255, 220)
        elif can_afford:
            bg_color = (20, 25, 38)
            border_color = (60, 95, 160)
            text_color = (230, 235, 255)
        else:
            bg_color = (35, 25, 25)
            border_color = (85, 60, 60)
            text_color = (180, 170, 170)
        
        # Card
        pygame.draw.rect(surface, bg_color, item_rect, border_radius=8)
        pygame.draw.rect(surface, border_color, item_rect, 2, border_radius=8)
        
        # Ícone compacto
        icon_size = 55
        icon_rect = pygame.Rect(item_rect.x + 10, item_rect.y + 10, icon_size, icon_size)
        pygame.draw.rect(surface, (0, 0, 0, 30), icon_rect, border_radius=6)
        
        icon_drawn = False
        try:
            if hasattr(self.game_state, 'shop_item_images') and item_key in self.game_state.shop_item_images:
                icon = self.game_state.shop_item_images[item_key]
                if icon is not None:
                    icon_scaled = pygame.transform.scale(icon, (icon_size - 8, icon_size - 8))
                    surface.blit(icon_scaled, (icon_rect.x + 4, icon_rect.y + 4))
                    icon_drawn = True
        except:
            pass
        
        if not icon_drawn:
            pygame.draw.rect(surface, border_color, icon_rect.inflate(-10, -10), border_radius=5)
        
        # Texto
        text_x = icon_rect.right + 12
        text_width = item_rect.width - (text_x - item_rect.x) - 10
        
        # Nome
        name_surface = FONT_MEDIUM.render(item["name"][:18], True, text_color)
        surface.blit(name_surface, (text_x, item_rect.y + 8))
        
        # Info compacta
        info_y = item_rect.y + 32
        
        if is_max_owned:
            status = FONT_SMALL.render("Máximo", True, (150, 255, 180))
            surface.blit(status, (text_x, info_y))
        elif not is_unlocked:
            unlock_req = item.get("unlock_requirement", 0)
            lock = FONT_SMALL.render(f"Bloqueado: {format_number(unlock_req)}", True, (140, 140, 150))
            surface.blit(lock, (text_x, info_y))
        else:
            # Preço em linha
            price_atual = item.get("current_price_atual", 0)
            price_bonus = item.get("current_price_bonus", 0)
            
            price_parts = []
            if price_atual > 0:
                price_parts.append(f"{format_number(price_atual)}")
            if price_bonus > 0:
                price_parts.append(f"+{price_bonus}")
            
            price_text = " ".join(price_parts)
            price_surface = FONT_SMALL.render(price_text, True, text_color)
            surface.blit(price_surface, (text_x, info_y))
        
        # Quantidade no canto
        if item['owned'] > 0:
            qty_text = f"x{item['owned']}"
            qty_surface = FONT_SMALL.render(qty_text, True, text_color)
            qty_x = item_rect.right - qty_surface.get_width() - 8
            
            # Badge pequeno
            badge_rect = pygame.Rect(qty_x - 4, item_rect.y + 8, qty_surface.get_width() + 8, 18)
            pygame.draw.rect(surface, (0, 0, 0, 80), badge_rect, border_radius=9)
            surface.blit(qty_surface, (qty_x, item_rect.y + 10))
        
        # Indicador de disponível
        if can_afford and is_unlocked and not is_max_owned:
            pygame.draw.circle(surface, (100, 220, 150), 
                             (item_rect.right - 10, item_rect.bottom - 10), 4)
    
    def handle_event(self, event):
        # Handle do botão de voltar manual
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.back_button_rect.collidepoint(event.pos):
                self.go_back()
                return
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                self.handle_shop_click(event.pos)
            elif event.button == 4:
                self.scroll_up()
            elif event.button == 5:
                self.scroll_down()
    
    def handle_shop_click(self, pos):
        scroll_area = pygame.Rect(20, 110, SCREEN_WIDTH - 40, SCREEN_HEIGHT - 180)
        if not scroll_area.collidepoint(pos):
            return
        
        adjusted_y = pos[1] - scroll_area.y + self.scroll_offset
        item_index = int(adjusted_y // self.item_height)
        
        shop_items = self.game_state.current_era.get_shop_items()
        items_list = list(shop_items.items())
        
        if 0 <= item_index < len(items_list):
            item_key, item = items_list[item_index]
            if self.shop_system.purchase_item(item_key):
                self.update_scroll_surface()
    
    def scroll_up(self):
        self.scroll_offset = max(0, self.scroll_offset - 45)
    
    def scroll_down(self):
        self.scroll_offset = min(self.max_scroll, self.scroll_offset + 45)
    
    def update(self, dt):
        if self.current_era_index != self.game_state.current_era_index:
            self.current_era_index = self.game_state.current_era_index
            self.scroll_offset = 0
            self.update_scroll_surface()
    
    def draw(self):
        # Fundo escuro simples
        self.screen.fill((10, 12, 18))
        
        self.draw_shop_header()
        self.draw_scroll_area()
        self.draw_progress_info()
        self.draw_back_button()
        self.draw_scroll_indicators()
    
    def draw_back_button(self):
        """Desenha botão de voltar com seta melhorada"""
        # Verifica hover
        mouse_pos = pygame.mouse.get_pos()
        is_hover = self.back_button_rect.collidepoint(mouse_pos)
        
        # Cores baseadas no hover
        if is_hover:
            bg_color = (35, 45, 65)
            border_color = (80, 110, 180)
            arrow_color = (255, 255, 255)
        else:
            bg_color = (25, 35, 50)
            border_color = (60, 90, 140)
            arrow_color = (200, 210, 230)
        
        # Fundo do botão
        pygame.draw.rect(self.screen, bg_color, self.back_button_rect, border_radius=10)
        pygame.draw.rect(self.screen, border_color, self.back_button_rect, 2, border_radius=10)
        
        # Desenha a seta para a esquerda (mais bonita)
        center_x = self.back_button_rect.centerx
        center_y = self.back_button_rect.centery
        
        # Seta com haste e ponta
        # Haste horizontal
        pygame.draw.line(self.screen, arrow_color, 
                        (center_x - 5, center_y), 
                        (center_x + 10, center_y), 4)
        
        # Triângulo da ponta
        arrow_tip = [
            (center_x - 10, center_y),      # Ponta esquerda
            (center_x - 2, center_y - 8),   # Ponta superior
            (center_x - 2, center_y + 8)    # Ponta inferior
        ]
        pygame.draw.polygon(self.screen, arrow_color, arrow_tip)
    
    def draw_shop_header(self):
        """Header compacto usando o mesmo método do progresso da era"""
        # Fundo
        pygame.draw.rect(self.screen, (18, 22, 32), (0, 0, SCREEN_WIDTH, 105))
        pygame.draw.line(self.screen, (60, 80, 120), (0, 104), (SCREEN_WIDTH, 104), 2)
        
        # Título simples
        title = FONT_LARGE.render("LOJA", True, (240, 200, 80))
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 28))
        self.screen.blit(title, title_rect)
        
        # Recursos compactos
        primary_currency = self.game_state.current_era.currency_names.get("primary", "Ossos")
        secondary_currency = self.game_state.current_era.currency_names.get("secondary", "Pernil")
        
        # Usa diretamente os atributos do game_state (mesmo método do progresso)
        primary_amount = getattr(self.game_state, 'bones', 0)
        secondary_amount = getattr(self.game_state, 'pernil', 0)
        
        # Debug
        print(f"DEBUG Loja - Primary ({primary_currency}): {primary_amount}, Secondary ({secondary_currency}): {secondary_amount}")
        
        # Cards menores
        card_y = 50
        card_width = 140
        card_height = 42
        
        # Card 1 - moeda primária
        card1_x = (SCREEN_WIDTH - (card_width * 2 + 10)) // 2
        card1 = pygame.Rect(card1_x, card_y, card_width, card_height)
        pygame.draw.rect(self.screen, (25, 35, 50), card1, border_radius=8)
        pygame.draw.rect(self.screen, (60, 90, 140), card1, 2, border_radius=8)
        
        label1 = FONT_TINY.render(primary_currency[:9], True, (140, 160, 190))
        value1 = FONT_MEDIUM.render(format_number(primary_amount), True, WHITE)
        self.screen.blit(label1, (card1.x + 8, card1.y + 5))
        self.screen.blit(value1, (card1.x + 8, card1.y + 20))
        
        # Card 2 - moeda secundária
        card2_x = card1_x + card_width + 10
        card2 = pygame.Rect(card2_x, card_y, card_width, card_height)
        pygame.draw.rect(self.screen, (50, 40, 25), card2, border_radius=8)
        pygame.draw.rect(self.screen, (200, 160, 80), card2, 2, border_radius=8)
        
        label2 = FONT_TINY.render(secondary_currency[:9], True, (200, 180, 130))
        value2 = FONT_MEDIUM.render(str(secondary_amount), True, WHITE)
        self.screen.blit(label2, (card2.x + 8, card2.y + 5))
        self.screen.blit(value2, (card2.x + 8, card2.y + 20))

    def draw_scroll_area(self):
        if not self.scroll_surface:
            return
        
        scroll_area = pygame.Rect(20, 110, SCREEN_WIDTH - 40, SCREEN_HEIGHT - 180)
        
        temp_surface = pygame.Surface(scroll_area.size)
        temp_surface.fill((12, 14, 20))
        
        source_rect = pygame.Rect(0, self.scroll_offset, scroll_area.width, scroll_area.height)
        temp_surface.blit(self.scroll_surface, (0, 0), source_rect)
        
        self.screen.blit(temp_surface, scroll_area)
        pygame.draw.rect(self.screen, (50, 65, 90), scroll_area, 2, border_radius=6)
    
    def draw_progress_info(self):
        """Progresso compacto"""
        progress_rect = pygame.Rect(20, SCREEN_HEIGHT - 65, SCREEN_WIDTH - 40, 50)
        pygame.draw.rect(self.screen, (20, 25, 35), progress_rect, border_radius=10)
        pygame.draw.rect(self.screen, (60, 80, 120), progress_rect, 2, border_radius=10)
        
        # CORRIGIDO - usa bones ao invés de resources
        primary_amount = self.game_state.bones
        era_target = getattr(self.game_state.current_era, 'advancement_requirement', 50000)
        progress = min(1.0, primary_amount / era_target)
        
        # Texto compacto
        label = FONT_TINY.render("Progresso da Era", True, (140, 160, 190))
        value = FONT_MEDIUM.render(f"{format_number(primary_amount)} / {format_number(era_target)}", True, WHITE)
        self.screen.blit(label, (progress_rect.x + 10, progress_rect.y + 6))
        self.screen.blit(value, (progress_rect.x + 10, progress_rect.y + 20))
        
        # Barra
        bar_rect = pygame.Rect(progress_rect.x + 10, progress_rect.y + 38, progress_rect.width - 20, 8)
        pygame.draw.rect(self.screen, (30, 35, 45), bar_rect, border_radius=4)
        
        if progress > 0:
            fill_width = int(bar_rect.width * progress)
            fill_rect = pygame.Rect(bar_rect.x, bar_rect.y, fill_width, bar_rect.height)
            pygame.draw.rect(self.screen, (80, 130, 210), fill_rect, border_radius=4)
        
        pygame.draw.rect(self.screen, (80, 100, 140), bar_rect, 1, border_radius=4)
    
    def draw_scroll_indicators(self):
        if self.max_scroll > 0:
            # Setas menores
            if self.scroll_offset > 0:
                up_pos = (SCREEN_WIDTH - 28, 125)
                pygame.draw.circle(self.screen, (25, 35, 50), up_pos, 12)
                pygame.draw.circle(self.screen, (60, 90, 140), up_pos, 12, 2)
                up_text = FONT_SMALL.render("▲", True, WHITE)
                up_rect = up_text.get_rect(center=up_pos)
                self.screen.blit(up_text, up_rect)
            
            if self.scroll_offset < self.max_scroll:
                down_pos = (SCREEN_WIDTH - 28, SCREEN_HEIGHT - 95)
                pygame.draw.circle(self.screen, (25, 35, 50), down_pos, 12)
                pygame.draw.circle(self.screen, (60, 90, 140), down_pos, 12, 2)
                down_text = FONT_SMALL.render("▼", True, WHITE)
                down_rect = down_text.get_rect(center=down_pos)
                self.screen.blit(down_text, down_rect)