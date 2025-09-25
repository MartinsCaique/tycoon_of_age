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
        self.item_height = 120
        
        # Botões
        self.back_button = Button(
            BUTTONS["back_button"],
            "Voltar",
            self.go_back,
            FONT_MEDIUM,
            GRAY
        )
        
        # Superfície de scroll
        self.scroll_surface = None
        self.update_scroll_surface()
        
    def go_back(self):
        self.ui_manager.change_screen("game")
    
    def update_scroll_surface(self):
        """Atualiza a superfície de scroll com os itens da loja"""
        shop_items = self.game_state.current_era.get_shop_items()
        items_list = list(shop_items.items())
        
        # Calcula altura necessária
        total_height = len(items_list) * self.item_height + 100
        scroll_area_height = SCREEN_HEIGHT - 200  # Espaço para header e footer
        
        if total_height > scroll_area_height:
            self.max_scroll = total_height - scroll_area_height
        else:
            self.max_scroll = 0
        
        # Cria superfície
        self.scroll_surface = pygame.Surface((SCREEN_WIDTH - 40, total_height))
        self.scroll_surface.fill((0, 0, 0, 0))  # Transparente
        
        # Desenha itens na superfície
        y_pos = 20
        for item_key, item in items_list:
            self.draw_shop_item_on_surface(self.scroll_surface, item_key, item, y_pos)
            y_pos += self.item_height
    
    def draw_shop_item_on_surface(self, surface, item_key, item, y_pos):
        """Desenha um item da loja na superfície de scroll"""
        # Fundo do item
        item_rect = pygame.Rect(10, y_pos, surface.get_width() - 20, self.item_height - 10)
        
        # Verifica se pode comprar
        can_afford = self.shop_system.can_afford_item(item_key, item)
        is_unlocked = item.get("unlocked", True)
        is_max_owned = item["owned"] >= item.get("max_owned", float('inf'))
        
        # Cor do fundo baseada no status
        if not is_unlocked:
            bg_color = (50, 50, 50)
            text_color = GRAY
        elif is_max_owned:
            bg_color = (30, 60, 30)
            text_color = GREEN
        elif can_afford:
            bg_color = (40, 40, 80)
            text_color = WHITE
        else:
            bg_color = (60, 40, 40)
            text_color = LIGHT_GRAY
        
        pygame.draw.rect(surface, bg_color, item_rect, border_radius=8)
        pygame.draw.rect(surface, WHITE, item_rect, 2, border_radius=8)
        
        # Ícone do item
        icon_rect = pygame.Rect(item_rect.x + 10, item_rect.y + 10, 60, 60)
        try:
            if hasattr(self.game_state, 'shop_item_images') and item_key in self.game_state.shop_item_images:
                icon = self.game_state.shop_item_images[item_key]
                icon_scaled = pygame.transform.scale(icon, (60, 60))
                surface.blit(icon_scaled, icon_rect)
        except:
            pygame.draw.rect(surface, GRAY, icon_rect)
        
        # Nome do item
        name_text = FONT_MEDIUM.render(item["name"], True, text_color)
        surface.blit(name_text, (icon_rect.right + 10, item_rect.y + 10))
        
        # Quantidade possuída
        owned_text = FONT_SMALL.render(f"Possuído: {item['owned']}", True, text_color)
        surface.blit(owned_text, (icon_rect.right + 10, item_rect.y + 35))
        
        # Preço
        price_bones = item.get("current_price_bones", item.get("base_price_bones", 0))
        price_pernil = item.get("current_price_pernil", item.get("base_price_pernil", 0))
        
        price_text = ""
        if price_bones > 0:
            price_text += f"{format_number(price_bones)} ossos"
        if price_pernil > 0:
            if price_text:
                price_text += " + "
            price_text += f"{price_pernil} pernis"
        
        if is_max_owned:
            price_text = "MÁXIMO"
        elif not is_unlocked:
            price_text = "BLOQUEADO"
        
        price_surface = FONT_SMALL.render(price_text, True, text_color)
        surface.blit(price_surface, (icon_rect.right + 10, item_rect.y + 55))
        
        # Descrição
        desc_lines = item["description"].split("\\n")
        desc_y = item_rect.y + 80
        for line in desc_lines:
            if line.strip():
                desc_surface = FONT_TINY.render(line, True, text_color)
                surface.blit(desc_surface, (icon_rect.right + 10, desc_y))
                desc_y += 16
    
    def handle_event(self, event):
        self.back_button.handle_event(event)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Clique esquerdo
                self.handle_shop_click(event.pos)
            elif event.button == 4:  # Scroll up
                self.scroll_up()
            elif event.button == 5:  # Scroll down
                self.scroll_down()
    
    def handle_shop_click(self, pos):
        """Processa cliques nos itens da loja"""
        # Ajusta posição pelo scroll
        scroll_area = pygame.Rect(20, 120, SCREEN_WIDTH - 40, SCREEN_HEIGHT - 200)
        if not scroll_area.collidepoint(pos):
            return
        
        adjusted_y = pos[1] - scroll_area.y + self.scroll_offset
        item_index = int(adjusted_y // self.item_height)
        
        shop_items = self.game_state.current_era.get_shop_items()
        items_list = list(shop_items.items())
        
        if 0 <= item_index < len(items_list):
            item_key, item = items_list[item_index]
            if self.shop_system.purchase_item(item_key):
                # Atualiza a superfície após compra
                self.update_scroll_surface()
    
    def scroll_up(self):
        self.scroll_offset = max(0, self.scroll_offset - 60)
    
    def scroll_down(self):
        self.scroll_offset = min(self.max_scroll, self.scroll_offset + 60)
    
    def update(self, dt):
        # Atualiza scroll surface se necessário
        pass
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Header
        self.draw_shop_header()
        
        # Área de scroll
        self.draw_scroll_area()
        
        # Informações de progresso
        self.draw_progress_info()
        
        # Botões
        self.back_button.draw(self.screen)
        
        # Indicadores de scroll
        self.draw_scroll_indicators()
    
    def draw_shop_header(self):
        """Desenha o cabeçalho da loja"""
        # Título
        title_text = FONT_LARGE.render("LOJA", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(title_text, title_rect)
        
        # Recursos do jogador
        bones_text = f"Ossos: {format_number(self.game_state.bones)}"
        pernil_text = f"Pernis: {self.game_state.pernil}"
        
        bones_surface = FONT_MEDIUM.render(bones_text, True, WHITE)
        pernil_surface = FONT_MEDIUM.render(pernil_text, True, WHITE)
        
        self.screen.blit(bones_surface, (20, 80))
        self.screen.blit(pernil_surface, (20, 105))
    
    def draw_scroll_area(self):
        """Desenha a área de scroll com os itens"""
        if not self.scroll_surface:
            return
        
        # Área de clipping
        scroll_area = pygame.Rect(20, 130, SCREEN_WIDTH - 40, SCREEN_HEIGHT - 230)
        
        # Cria uma superfície temporária para clipping
        temp_surface = pygame.Surface(scroll_area.size)
        temp_surface.fill(BLACK)
        
        # Desenha a parte visível da scroll surface
        source_rect = pygame.Rect(0, self.scroll_offset, scroll_area.width, scroll_area.height)
        temp_surface.blit(self.scroll_surface, (0, 0), source_rect)
        
        # Desenha na tela
        self.screen.blit(temp_surface, scroll_area)
        
        # Borda da área de scroll
        pygame.draw.rect(self.screen, WHITE, scroll_area, 2)
    
    def draw_progress_info(self):
        """Desenha informações de progresso da era"""
        era_target = 50000  # Meta da era pré-histórica
        progress = min(1.0, self.game_state.bones / era_target)
        
        # Barra de progresso
        progress_rect = pygame.Rect(20, SCREEN_HEIGHT - 80, SCREEN_WIDTH - 40, 20)
        progress_bar = ProgressBar(progress_rect, era_target, self.game_state.bones)
        progress_bar.draw(self.screen)
        
        # Texto de progresso
        progress_text = f"Progresso para próxima era: {format_number(self.game_state.bones)}/{format_number(era_target)}"
        text_surface = FONT_SMALL.render(progress_text, True, WHITE)
        self.screen.blit(text_surface, (20, SCREEN_HEIGHT - 100))
    
    def draw_scroll_indicators(self):
        """Desenha indicadores de scroll"""
        if self.max_scroll > 0:
            # Seta para cima
            if self.scroll_offset > 0:
                up_arrow = FONT_MEDIUM.render("▲", True, WHITE)
                self.screen.blit(up_arrow, (SCREEN_WIDTH - 30, 140))
            
            # Seta para baixo
            if self.scroll_offset < self.max_scroll:
                down_arrow = FONT_MEDIUM.render("▼", True, WHITE)
                self.screen.blit(down_arrow, (SCREEN_WIDTH - 30, SCREEN_HEIGHT - 120))
