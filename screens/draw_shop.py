import pygame
import math
from config import *

def draw_shop(screen, game):
    """Desenha a tela da loja com sistema completo de compras e scroll."""
    
    # Fundo da loja
    screen.fill(DARK_GREEN)
    
    # Gradiente de fundo
    for y in range(SCREEN_HEIGHT):
        alpha = int(50 * (1 - y / SCREEN_HEIGHT))
        color = (0, 100 + alpha, 0)
        pygame.draw.line(screen, color, (0, y), (SCREEN_WIDTH, y))
    
    # Cabeçalho da loja
    draw_shop_header(screen, game)
    
    # Área de scroll para itens
    draw_shop_scroll_area(screen, game)
    
    # Informações de progresso
    draw_progress_info(screen, game)
    
    # Botão voltar
    draw_back_button(screen)
    
    # NOVO: Botão de próxima era (se disponível)
    if game.can_advance_era:
        draw_next_era_button(screen, game)
    
    # Indicadores de scroll
    draw_scroll_indicators(screen, game)

def draw_shop_header(screen, game):
    """Desenha o cabeçalho da loja."""
    # Fundo do cabeçalho
    header_rect = pygame.Rect(0, 0, SCREEN_WIDTH, 100)
    header_surface = pygame.Surface((header_rect.width, header_rect.height))
    header_surface.set_alpha(200)
    header_surface.fill(BLACK)
    screen.blit(header_surface, header_rect.topleft)
    
    # Título da loja
    title_store = "🏪 LOJA PRIMITIVA"
    title = FONT_LARGE.render(title_store, True, GOLD)
    title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 20))
    screen.blit(title, title_rect)
    
    # Era atual
    era_text = FONT_SMALL.render(f"📍 {game.era_name} - Era {game.current_era}", True, WHITE)
    screen.blit(era_text, (10, 45))
    
    # Recursos do jogador
    bones_text = FONT_SMALL.render(f"💀 Ossos: {game.bones:,}", True, WHITE)
    screen.blit(bones_text, (10, 65))
    
    pernil_text = FONT_SMALL.render(f"🍖 Pernis: {game.pernil}", True, RED)
    screen.blit(pernil_text, (10, 80))
    
    # Produção atual
    if game.auto_bones_per_second > 0:
        production_text = FONT_TINY.render(f"⚡ Produção: {game.auto_bones_per_second:.1f}/s", True, GREEN)
        screen.blit(production_text, (SCREEN_WIDTH - 130, 65))

def draw_shop_scroll_area(screen, game):
    """Desenha a área de scroll com todos os itens da loja."""
    # Área visível para itens
    scroll_area = pygame.Rect(0, 100, SCREEN_WIDTH, SCREEN_HEIGHT - 180)
    
    # Cria uma surface para o scroll
    total_items = len(game.shop_items)
    item_height = 85
    total_height = total_items * item_height
    
    # Surface do conteúdo (pode ser maior que a tela)
    content_surface = pygame.Surface((SCREEN_WIDTH, max(total_height, scroll_area.height)), pygame.SRCALPHA)
    
    # Desenha todos os itens na surface de conteúdo
    for i, (item_key, item) in enumerate(game.shop_items.items()):
        y_pos = i * item_height
        draw_shop_item_on_surface(content_surface, game, item_key, item, y_pos)
    
    # Aplica o offset de scroll e desenha a parte visível
    visible_rect = pygame.Rect(0, -game.shop_scroll_offset, SCREEN_WIDTH, scroll_area.height)
    screen.blit(content_surface, scroll_area.topleft, visible_rect)
    
    # Desenha bordas da área de scroll
    pygame.draw.rect(screen, WHITE, scroll_area, 2)

def draw_shop_item_on_surface(surface, game, item_key, item, y_pos):
    """Desenha um item individual da loja na surface de conteúdo."""
    item_rect = pygame.Rect(10, y_pos, SCREEN_WIDTH - 40, 80)
    
    # Determina cor baseada no estado do item
    if not item["unlocked"]:
        bg_color = GRAY
        text_color = WHITE
        status = "🔒 BLOQUEADO"
        status_color = RED
    elif item["owned"] >= item["max_owned"]:
        bg_color = BLUE
        text_color = WHITE  
        status = "✅ MÁXIMO"
        status_color = GREEN
    elif game.can_afford_item(item_key):
        bg_color = GREEN
        text_color = WHITE
        status = "💰 DISPONÍVEL"
        status_color = GREEN
    else:
        bg_color = RED
        text_color = WHITE
        status = "❌ SEM RECURSOS"
        status_color = RED
    
    # Desenha fundo do item com gradiente
    pygame.draw.rect(surface, bg_color, item_rect, border_radius=10)
    
    # Gradiente interno para dar profundidade
    for i in range(5):
        alpha = 50 - i * 10
        lighter_color = tuple(min(255, c + alpha) for c in bg_color)
        inner_rect = pygame.Rect(item_rect.x + i, item_rect.y + i, 
                               item_rect.width - 2*i, item_rect.height - 2*i)
        pygame.draw.rect(surface, lighter_color, inner_rect, 1, border_radius=10-i)
    
    # Borda externa
    pygame.draw.rect(surface, WHITE, item_rect, 2, border_radius=10)
    
    # Espaço para imagem (quadrado à esquerda)
    image_rect = pygame.Rect(item_rect.x + 10, item_rect.y + 10, 60, 60)
    pygame.draw.rect(surface, WHITE, image_rect, border_radius=8)
    pygame.draw.rect(surface, GRAY, image_rect, 1, border_radius=8)
    
    # Desenha a imagem real se disponível
    if item.get("image"):
        surface.blit(item["image"], image_rect.topleft)
    else:
        # Fallback para emoji
        image_text = FONT_LARGE.render(item["image_placeholder"], True, BLACK)
        image_text_rect = image_text.get_rect(center=image_rect.center)
        surface.blit(image_text, image_text_rect)
    
    # Informações do item
    info_x = item_rect.x + 80
    info_y = item_rect.y + 5
    
    # Nome do item
    name_text = FONT_MEDIUM.render(item["name"], True, text_color)
    surface.blit(name_text, (info_x, info_y))
    
    # Quantidade possuída com barra de progresso
    owned_text = FONT_SMALL.render(f"Possuído: {item['owned']}/{item['max_owned']}", True, text_color)
    surface.blit(owned_text, (info_x, info_y + 22))
    
    # Barra de progresso para quantidade
    progress_rect = pygame.Rect(info_x, info_y + 40, 120, 8)
    pygame.draw.rect(surface, GRAY, progress_rect)
    if item["max_owned"] > 0:
        progress_width = int((item["owned"] / item["max_owned"]) * progress_rect.width)
        progress_fill = pygame.Rect(progress_rect.x, progress_rect.y, progress_width, progress_rect.height)
        pygame.draw.rect(surface, GREEN if item["owned"] >= item["max_owned"] else BLUE, progress_fill)
    
    # Preço
    if item["unlocked"] and item["owned"] < item["max_owned"]:
        price_text = f"💀{item['current_price_bones']:,}"
        if item["current_price_pernil"] > 0:
            price_text += f" 🍖{item['current_price_pernil']}"
        price_surface = FONT_SMALL.render(price_text, True, GOLD)
        surface.blit(price_surface, (info_x, info_y + 52))
    
    # Status no canto direito
    status_text = FONT_TINY.render(status, True, status_color)
    surface.blit(status_text, (item_rect.right - status_text.get_width() - 15, info_y + 5))
    
    # Produção por segundo
    if item["bones_per_second"] > 0:
        production_text = FONT_TINY.render(f"+{item['bones_per_second']}/s", True, GREEN)
        surface.blit(production_text, (item_rect.right - production_text.get_width() - 15, info_y + 25))

def draw_progress_info(screen, game):
    """Desenha informações de progresso da era."""
    # Fundo semi-transparente
    progress_rect = pygame.Rect(5, SCREEN_HEIGHT - 75, SCREEN_WIDTH - 10, 70)
    progress_surface = pygame.Surface((progress_rect.width, progress_rect.height))
    progress_surface.set_alpha(220)
    progress_surface.fill(BLACK)
    screen.blit(progress_surface, progress_rect.topleft)
    
    # Borda
    pygame.draw.rect(screen, GOLD, progress_rect, 2, border_radius=5)
    
    # Progresso de itens comprados
    total_owned = game.get_total_items_owned()
    total_max = game.get_total_max_items()
    items_text = FONT_SMALL.render(f"📦 Progresso dos Itens: {total_owned}/{total_max}", True, WHITE)
    screen.blit(items_text, (progress_rect.x + 10, progress_rect.y + 10))
    
    # Barra de progresso para itens
    bar_rect = pygame.Rect(progress_rect.x + 10, progress_rect.y + 30, progress_rect.width - 20, 15)
    pygame.draw.rect(screen, GRAY, bar_rect)
    
    if total_max > 0:
        fill_width = int((total_owned / total_max) * bar_rect.width)
        fill_rect = pygame.Rect(bar_rect.x, bar_rect.y, fill_width, bar_rect.height)
        color = GOLD if game.can_advance_era else GREEN
        pygame.draw.rect(screen, color, fill_rect)
    
    # Status de avanço da era
    if game.can_advance_era:
        advance_text = FONT_SMALL.render("🎉 PRONTO PARA PRÓXIMA ERA!", True, GOLD)
        screen.blit(advance_text, (progress_rect.x + 10, progress_rect.y + 50))
    else:
        remaining = total_max - total_owned
        remaining_text = FONT_SMALL.render(f"🎯 Faltam {remaining} itens para próxima era", True, WHITE)
        screen.blit(remaining_text, (progress_rect.x + 10, progress_rect.y + 50))

def draw_next_era_button(screen, game):
    """Desenha o botão de próxima era."""
    # Posição do botão (canto superior direito)
    button_rect = pygame.Rect(SCREEN_WIDTH - 160, 45, 150, 35)
    
    # Cor baseada na capacidade de comprar
    if game.bones >= game.next_era_cost:
        bg_color = GOLD
        text_color = BLACK
    else:
        bg_color = GRAY
        text_color = WHITE
    
    # Desenha botão com efeito brilhante se disponível
    if game.bones >= game.next_era_cost:
        # Efeito brilhante
        glow_rect = pygame.Rect(button_rect.x - 3, button_rect.y - 3, 
                              button_rect.width + 6, button_rect.height + 6)
        pygame.draw.rect(screen, WHITE, glow_rect, border_radius=12)
    
    pygame.draw.rect(screen, bg_color, button_rect, border_radius=10)
    pygame.draw.rect(screen, WHITE, button_rect, 2, border_radius=10)
    
    # Texto do botão
    button_text = FONT_SMALL.render("PRÓXIMA ERA", True, text_color)
    button_text_rect = button_text.get_rect(center=(button_rect.centerx, button_rect.y + 8))
    screen.blit(button_text, button_text_rect)
    
    # Preço
    price_text = FONT_TINY.render(f"💀{game.next_era_cost:,}", True, text_color)
    price_text_rect = price_text.get_rect(center=(button_rect.centerx, button_rect.y + 22))
    screen.blit(price_text, price_text_rect)
    
    # Atualiza botão na configuração global
    BUTTONS["next_era_button"] = button_rect

def draw_scroll_indicators(screen, game):
    """Desenha indicadores de scroll lateral."""
    if game.max_shop_scroll < 0:  # Há conteúdo para scroll
        # Barra de scroll vertical
        scroll_bar_rect = pygame.Rect(SCREEN_WIDTH - 15, 100, 10, SCREEN_HEIGHT - 180)
        pygame.draw.rect(screen, GRAY, scroll_bar_rect, border_radius=5)
        
        # Indicador de posição
        total_height = abs(game.max_shop_scroll) + (SCREEN_HEIGHT - 180)
        visible_height = SCREEN_HEIGHT - 180
        indicator_height = max(20, int((visible_height / total_height) * scroll_bar_rect.height))
        
        scroll_ratio = abs(game.shop_scroll_offset) / abs(game.max_shop_scroll) if game.max_shop_scroll != 0 else 0
        indicator_y = scroll_bar_rect.y + int(scroll_ratio * (scroll_bar_rect.height - indicator_height))
        
        indicator_rect = pygame.Rect(scroll_bar_rect.x, indicator_y, scroll_bar_rect.width, indicator_height)
        pygame.draw.rect(screen, WHITE, indicator_rect, border_radius=5)
        
        # Setas de direção
        if game.shop_scroll_offset < 0:  # Pode scrollar para cima
            arrow_up = FONT_SMALL.render("▲", True, WHITE)
            screen.blit(arrow_up, (SCREEN_WIDTH - 25, 85))
        
        if game.shop_scroll_offset > game.max_shop_scroll:  # Pode scrollar para baixo
            arrow_down = FONT_SMALL.render("▼", True, WHITE)
            screen.blit(arrow_down, (SCREEN_WIDTH - 25, SCREEN_HEIGHT - 95))

def draw_back_button(screen):
    """Desenha o botão de voltar."""
    back_btn = BUTTONS["back_button"]
    pygame.draw.rect(screen, RED, back_btn, border_radius=8)
    pygame.draw.rect(screen, WHITE, back_btn, 2, border_radius=8)
    
    text = FONT_SMALL.render("⬅️ VOLTAR", True, WHITE)
    text_rect = text.get_rect(center=back_btn.center)
    screen.blit(text, text_rect)