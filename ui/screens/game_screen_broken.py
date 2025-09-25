import pygame
        # Componentes UI
        # self.resource_display = ResourceDisplay()
        # self.shop_button = Button(
        #     BUTTONS["shop_button"],
        #     "Loja",
        #     self.open_shop,
        #     FONT_SMALL,
        #     BLUE
        # )
        
        # self.roulette_button = Button(
        #     BUTTONS["roulette_button"],
        #     "Roleta",
        #     self.open_roulette,
        #     FONT_SMALL,
        #     GOLD
        # )
import time
from ui.base_screen import BaseScreen
from ui.components.button import Button
from ui.components.resource_display import ResourceDisplay
from utils.constants import *
from utils.helpers import format_number

class GameScreen(BaseScreen):
    def __init__(self, screen, ui_manager, game_state, event_system):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.game_state = game_state
        self.event_system = event_system
        
        # Componentes UI
        self.resource_display = ResourceDisplay()
        self.shop_button = Button(
            BUTTONS["shop_button"],
            "Loja",
            self.open_shop,
            FONT_MEDIUM,
            BLUE
        )
        
        # Sistema de efeitos visuais
        self.floating_texts = []
        self.floating_icons = []
        self.click_effects = []
        self.pernil_gifts = []
        
        # Inscrever-se em eventos
        self.event_system.subscribe("resource_gained", self.on_resource_gained)
        self.event_system.subscribe("pernil_gift", self.on_pernil_gift)
        
    def open_shop(self):
        self.ui_manager.change_screen("shop")
    
    def on_resource_gained(self, data):
        """Callback para quando recursos são ganhos"""
        resource_type = data.get("type", "bones")
        amount = data.get("amount", 1)
        pos = data.get("pos", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        
        # Adiciona texto flutuante
        self.add_floating_text(f"+{amount}", pos, GREEN if resource_type == "bones" else GOLD)
        
        # Adiciona ícone flutuante
        if resource_type == "bones":
            self.add_floating_icon("./assets/images/prehistoric/osso.png", pos)
        elif resource_type == "pernil":
            self.add_floating_icon("./assets/images/prehistoric/pernil.png", pos)
    
    def on_pernil_gift(self, data):
        """Callback para presentes de pernil"""
        pos = data.get("pos", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        amount = data.get("amount", 1)
        
        # Efeito especial para pernil
        self.pernil_gifts.append({
            "pos": pos,
            "start_time": time.time(),
            "duration": 2.0
        })
    
    def add_floating_text(self, text, pos, color=WHITE):
        from ui.components.floating_text import FloatingText
        self.floating_texts.append(FloatingText(text, pos, color))
    
    def add_floating_icon(self, image_path, pos):
        from ui.components.floating_text import FloatingIcon
        self.floating_icons.append(FloatingIcon(image_path, pos))
    
    def handle_event(self, event):
        # Primeiro verifica se clicou em algum botão
        button_clicked = self.shop_button.handle_event(event)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and not button_clicked:  # Clique esquerdo e não foi em botão
                # Clique na área de jogo (toda a tela, exceto botões)
                self.handle_click(event.pos)
    
    def handle_click(self, pos):
        """Processa clique na área de jogo"""
        # Ganhar ossos
        bones_gained = 1
        self.game_state.bones += bones_gained
        
        # Publicar evento
        self.event_system.publish("resource_gained", {
            "type": "bones",
            "amount": bones_gained,
            "pos": pos
        })
        
        # Chance de ganhar pernil
        import random
        if random.random() < 0.1:  # 10% de chance
            self.game_state.pernil += 1
            self.event_system.publish("resource_gained", {
                "type": "pernil",
                "amount": 1,
                "pos": pos
            })
            self.event_system.publish("pernil_gift", {
                "pos": pos,
                "amount": 1
            })
        
        # Efeito de clique
        self.click_effects.append({
            "pos": pos,
            "start_time": time.time(),
            "duration": 0.3
        })
    
    def update(self, dt):
        current_time = time.time()
        
        # Atualizar textos flutuantes
        self.floating_texts = [text for text in self.floating_texts if text.update(dt)]
        
        # Atualizar ícones flutuantes
        self.floating_icons = [icon for icon in self.floating_icons if icon.update(dt)]
        
        # Atualizar efeitos de clique
        self.click_effects = [effect for effect in self.click_effects 
                             if current_time - effect["start_time"] < effect["duration"]]
        
        # Atualizar presentes de pernil
        self.pernil_gifts = [gift for gift in self.pernil_gifts 
                           if current_time - gift["start_time"] < gift["duration"]]
    
    def draw(self):
        # Background
        self.draw_background()
        
        # Elementos do jogo
        self.draw_game_elements()
        
        # HUD
        self.resource_display.render(self.screen, self.game_state)
        
        # Botões
        self.shop_button.draw(self.screen)
        
        # Efeitos visuais
        self.draw_effects()
    
    def draw_background(self):
        """Desenha o background da era atual"""
        try:
            background = pygame.image.load("./assets/images/prehistoric/background.png")
            background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
            self.screen.blit(background, (0, 0))
        except:
            self.screen.fill(BROWN)
    
    def draw_game_elements(self):
        """Desenha elementos específicos da era atual"""
        # Desenhar elementos de background comprados
        self.draw_background_elements()
        
        # Instrução para clicar em qualquer lugar
        instruction_text = FONT_SMALL.render("Clique em qualquer lugar para coletar ossos!", True, WHITE)
        instruction_rect = instruction_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        self.screen.blit(instruction_text, instruction_rect)
    
    def draw_background_elements(self):
        """Desenha elementos de background comprados com seus contadores"""
        if not hasattr(self.game_state, 'background_elements'):
            return
        
        from utils.image_loader import ImageLoader
        from utils.constants import FONT_SMALL, WHITE, BLACK
        
        # Mapping dos background elements para as imagens corretas
        element_image_mapping = {
            "rocks": "pedra",
            "fishing_spots": "vara_pesca", 
            "cut_trees": "machado",
            "workers": "cave_man",
            "caves": "caverna",
            "diplodocos": "diplodoco",
            "t_rex": "t_rex"
        }
        
        for element_type, elements in self.game_state.background_elements.items():
            for element in elements:
                try:
                    # Carregar imagem do elemento
                    image_name = element_image_mapping.get(element_type, element_type)
                    image_path = f"./assets/images/prehistoric/{image_name}.png"
                    image = ImageLoader.load_image(image_path)
                    
                    if image:
                        # Aplicar escala
                        scale = element.get("scale", 1.0)
                        width = int(image.get_width() * scale * 0.5)  # Reduzir um pouco o tamanho
                        height = int(image.get_height() * scale * 0.5)
                        scaled_image = pygame.transform.scale(image, (width, height))
                        
                        # Posição
                        pos = element["pos"]
                        self.screen.blit(scaled_image, pos)
                        
                        # Desenhar contador se > 1
                        count = element.get("count", 1)
                        if count > 1:
                            count_text = FONT_SMALL.render(str(count), True, WHITE)
                            # Fundo preto para o texto
                            text_rect = count_text.get_rect()
                            bg_rect = text_rect.inflate(6, 2)
                            bg_rect.topleft = (pos[0] + width - bg_rect.width, pos[1])
                            pygame.draw.rect(self.screen, BLACK, bg_rect)
                            self.screen.blit(count_text, bg_rect.topleft)
                            
                except Exception as e:
                    # Em caso de erro, desenhar um retângulo simples
                    pygame.draw.rect(self.screen, BROWN, (element["pos"][0], element["pos"][1], 30, 30))
                    count = element.get("count", 1)
                    if count > 1:
                        count_text = FONT_SMALL.render(str(count), True, WHITE)
                        self.screen.blit(count_text, (element["pos"][0] + 35, element["pos"][1]))
        
        # Instrução para clicar em qualquer lugar
    
    def draw_effects(self):
        """Desenha todos os efeitos visuais"""
        current_time = time.time()
        
        # Textos flutuantes
        for text in self.floating_texts:
            text.draw(self.screen)
        
        # Ícones flutuantes
        for icon in self.floating_icons:
            icon.draw(self.screen)
        
        # Efeitos de clique
        for effect in self.click_effects:
            elapsed = current_time - effect["start_time"]
            progress = elapsed / effect["duration"]
            if progress < 1.0:
                alpha = int(255 * (1 - progress))
                radius = int(20 * progress)
                
                # Círculo expansivo
                circle_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(circle_surface, (*WHITE, alpha), (radius, radius), radius, 2)
                
                pos = effect["pos"]
                self.screen.blit(circle_surface, (pos[0] - radius, pos[1] - radius))
        
        # Presentes de pernil
        for gift in self.pernil_gifts:
            elapsed = current_time - gift["start_time"]
            progress = elapsed / gift["duration"]
            if progress < 1.0:
                alpha = int(255 * (1 - progress))
                size = int(50 * (1 + progress * 0.5))
                
                # Efeito de brilho para pernil
                gift_surface = pygame.Surface((size, size), pygame.SRCALPHA)
                pygame.draw.circle(gift_surface, (*GOLD, alpha // 3), (size // 2, size // 2), size // 2)
                
                pos = gift["pos"]
                self.screen.blit(gift_surface, (pos[0] - size // 2, pos[1] - size // 2))