import pygame
import time
from ui.base_screen import BaseScreen
from ui.components.button import Button
from ui.components.resource_display import ResourceDisplay
from ui.components.event_notification import EventNotification
from utils.constants import *
from utils.helpers import format_number
from utils.image_loader import ImageLoader

# Tamanho fixo para todas as imagens flutuantes
FLOATING_ICON_SIZE = 32  # ajuste para o tamanho que você quiser

class GameScreen(BaseScreen):
    def __init__(self, screen, ui_manager, game_state, event_system, roulette_system=None, audio_system=None):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.game_state = game_state
        self.event_system = event_system
        self.roulette_system = roulette_system
        self.audio_system = audio_system

        # Componentes UI
        self.resource_display = ResourceDisplay()
        self.shop_button = Button(BUTTONS["shop_button"], "Loja", self.open_shop, FONT_MEDIUM, BLUE)
        self.roulette_button = Button(BUTTONS["roulette_button"], "Roleta", self.open_roulette, FONT_SMALL, GOLD)

        # Sistema de efeitos visuais
        self.floating_texts = []
        self.floating_icons = []
        self.click_effects = []
        self.pernil_gifts = []
        self.event_notifications = []

        # Inscrever-se em eventos
        self.event_system.subscribe("resource_gained", self.on_resource_gained)
        self.event_system.subscribe("pernil_gift", self.on_pernil_gift)
        self.event_system.subscribe("random_event_occurred", self.on_random_event)
        self.event_system.subscribe("item_unlocked", self.on_item_unlocked)

        # Carregar assets iniciais da era
        self.reload_era_assets()
        self._last_era_index = self.game_state.current_era_index

        # Toca música de fundo da era atual
        if self.audio_system:
            era_name = getattr(self.game_state.current_era, "name", None)
            if era_name:
                self.audio_system.play_background_music(era_name)

    # ======================
    # Métodos de UI
    # ======================
    def open_shop(self):
        self.ui_manager.change_screen("shop")

    def open_roulette(self):
        self.ui_manager.change_screen("roulette")

    # ======================
    # Assets
    # ======================
    def reload_era_assets(self):
        paths = self.game_state.current_era.get_image_paths()
        self.background_path = paths.get("background")
        self.bone_image_path = paths.get("bone")
        self.pernil_image_path = paths.get("pernil")
        self.shop_item_images = paths.get("items", {})

        # Atualiza a música automaticamente
        if self.audio_system:
            era_name = getattr(self.game_state.current_era, "name", None)
            if era_name:
                self.audio_system.play_background_music(era_name)

    # ======================
    # Eventos de jogo
    # ======================
    def on_resource_gained(self, data):
        resource_type = data.get("type", "bones")
        amount = data.get("amount", 1)
        pos = data.get("pos", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.add_floating_text(f"+{amount}", pos, GREEN if resource_type == "bones" else GOLD)
        if resource_type == "bones" and self.bone_image_path:
            self.add_floating_icon(self.bone_image_path, pos)
        elif resource_type == "pernil" and self.pernil_image_path:
            self.add_floating_icon(self.pernil_image_path, pos)
            # Toca SFX do pernil automaticamente
            if self.audio_system:
                era_name = getattr(self.game_state.current_era, "name", None)
                if era_name:
                    self.audio_system.play_sfx(era_name, "pernil_gift")
    
    def on_pernil_gift(self, data):
        pos = data.get("pos", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.pernil_gifts.append({"pos": pos, "start_time": time.time(), "duration": 1.5})
    
    def on_random_event(self, data):
        notification = EventNotification(data)
        self.event_notifications.append(notification)
        # Toca SFX se houver efeito de pernil
        if self.audio_system and "pernil" in data["event"].get("effect", {}):
            era_name = getattr(self.game_state.current_era, "name", None)
            if era_name:
                self.audio_system.play_sfx(era_name, "pernil_gift")
    
    def on_item_unlocked(self, data):
        item_key = data["item"]
        item = self.game_state.current_era.get_shop_items().get(item_key, {})
        notification_data = {
            "event": {"name": "Item Desbloqueado!", "effect": {}},
            "message": f"{item.get('name', item_key)} agora está disponível na loja!",
            "type": "positive"
        }
        self.event_notifications.append(EventNotification(notification_data))
        # Toca SFX de compra/desbloqueio
        if self.audio_system:
            era_name = getattr(self.game_state.current_era, "name", None)
            if era_name:
                self.audio_system.play_sfx(era_name, "purchase")

    # ======================
    # Floating icons/text
    # ======================
    def add_floating_text(self, text, pos, color):
        from ui.components.floating_text import FloatingText
        self.floating_texts.append(FloatingText(text, pos, color))
    
    def add_floating_icon(self, image_path, pos):
        from ui.components.floating_text import FloatingIcon
        # Sempre usa tamanho fixo
        self.floating_icons.append(FloatingIcon(image_path, pos, size=FLOATING_ICON_SIZE))

    # ======================
    # Eventos do mouse
    # ======================
    def handle_event(self, event):
        button_clicked = self.shop_button.handle_event(event) or \
                         (self.roulette_system and self.roulette_system.is_roulette_unlocked() and self.roulette_button.handle_event(event))
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not button_clicked:
            self.handle_click(event.pos)
    
    def handle_click(self, pos):
        bones_gained = 1
        self.game_state.add_bones(bones_gained)
        self.event_system.publish("resource_gained", {"type": "bones", "amount": bones_gained, "pos": pos})
        
        import random
        if random.random() < 0.1:
            self.game_state.pernil += 1
            self.event_system.publish("resource_gained", {"type": "pernil", "amount": 1, "pos": pos})
            self.event_system.publish("pernil_gift", {"pos": pos, "amount": 1})
        
        self.click_effects.append({"pos": pos, "start_time": time.time(), "duration": 0.3})
        # Toca SFX de clique automaticamente
        if self.audio_system:
            era_name = getattr(self.game_state.current_era, "name", None)
            if era_name:
                self.audio_system.play_sfx(era_name, "click")

    # ======================
    # Atualização de frames
    # ======================
    def update(self, dt):
        current_time = time.time()
        self.floating_texts = [text for text in self.floating_texts if text.update(dt)]
        self.floating_icons = [icon for icon in self.floating_icons if icon.update(dt)]
        self.click_effects = [effect for effect in self.click_effects if current_time - effect["start_time"] < effect["duration"]]
        self.pernil_gifts = [gift for gift in self.pernil_gifts if current_time - gift["start_time"] < gift["duration"]]
        self.event_notifications = [notif for notif in self.event_notifications if notif.update(dt)]
        
        # Atualiza assets se a era mudou
        if getattr(self, "_last_era_index", None) != self.game_state.current_era_index:
            self.reload_era_assets()
            self._last_era_index = self.game_state.current_era_index

        # Tocar música da nova era
            if self.audio_system:
              era_name = self.game_state.current_era.__class__.__name__.lower()
              self.audio_system.play_background_music(era_name)



    # ======================
    # Desenho de tela
    # ======================
    def draw(self):
        self.draw_background()
        self.draw_game_elements()
        self.resource_display.render(self.screen, self.game_state)
        self.shop_button.draw(self.screen)
        if self.roulette_system and self.roulette_system.is_roulette_unlocked():
            self.roulette_button.draw(self.screen)
        self.draw_effects()

    def draw_background(self):
        try:
            if self.background_path:
                bg = pygame.image.load(self.background_path)
                bg = pygame.transform.scale(bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
                self.screen.blit(bg, (0, 0))
            else:
                self.screen.fill(BROWN)
        except Exception as e:
            print(f"[WARNING] Erro ao carregar background: {e}")
            self.screen.fill(BROWN)

    def draw_game_elements(self):
        self.draw_background_elements()
        text = FONT_SMALL.render("Clique em qualquer lugar para coletar ossos!", True, WHITE)
        self.screen.blit(text, text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT-50)))

    def draw_background_elements(self):
        if not hasattr(self.game_state, 'background_elements'):
            return
        
        element_mapping = {
            "rocks": "pedra", "fishing_spots": "vara_pesca", "cut_trees": "machado",
            "workers": "cave_man", "caves": "caverna", "diplodocos": "diplodoco",
            "t_rex": "t_rex", "salt_mines": "sal", "camel_caravans": "camelo",
            "mummy_tombs": "mumia", "pyramids": "piramide", "royal_palaces": "cleopatra",
            "anubis_statues": "anubis"
        }
    
        for element_type, elements in self.game_state.background_elements.items():
            for element in elements:
                try:
                    img_name = element_mapping.get(element_type, element_type)
                    img_path = self.shop_item_images.get(img_name)
                    img = ImageLoader.load_image(img_path)
                    if img:
                        scale = element.get("scale", 1.0)
                        w, h = int(img.get_width()*scale*0.5), int(img.get_height()*scale*0.5)
                        img_scaled = pygame.transform.scale(img, (w, h))
                        self.screen.blit(img_scaled, element["pos"])
                        
                        count = element.get("count", 1)
                        if count > 1:
                            count_text = FONT_SMALL.render(str(count), True, WHITE)
                            bg_rect = count_text.get_rect().inflate(6, 2)
                            bg_rect.topleft = (element["pos"][0]+w-bg_rect.width, element["pos"][1])
                            pygame.draw.rect(self.screen, BLACK, bg_rect)
                            self.screen.blit(count_text, bg_rect.topleft)
                except:
                    pass  # Quadrado marrom removido



        if not hasattr(self.game_state, 'background_elements'):
            return
        
        element_mapping = {
            "rocks": "pedra", "fishing_spots": "vara_pesca", "cut_trees": "machado",
            "workers": "cave_man", "caves": "caverna", "diplodocos": "diplodoco",
            "t_rex": "t_rex", "salt_mines": "sal", "camel_caravans": "camelo",
            "mummy_tombs": "mumia", "pyramids": "piramide", "royal_palaces": "cleopatra",
            "anubis_statues": "anubis"
        }
        
        for element_type, elements in self.game_state.background_elements.items():
            for element in elements:
                try:
                    img_name = element_mapping.get(element_type, element_type)
                    img_path = self.shop_item_images.get(img_name)
                    img = ImageLoader.load_image(img_path)
                    if img:
                        scale = element.get("scale", 1.0)
                        w, h = int(img.get_width()*scale*0.5), int(img.get_height()*scale*0.5)
                        img_scaled = pygame.transform.scale(img, (w, h))
                        self.screen.blit(img_scaled, element["pos"])
                        
                        count = element.get("count", 1)
                        if count > 1:
                            count_text = FONT_SMALL.render(str(count), True, WHITE)
                            bg_rect = count_text.get_rect().inflate(6, 2)
                            bg_rect.topleft = (element["pos"][0]+w-bg_rect.width, element["pos"][1])
                            pygame.draw.rect(self.screen, BLACK, bg_rect)
                            self.screen.blit(count_text, bg_rect.topleft)
                except:
                    pygame.draw.rect(self.screen, BROWN, (*element["pos"], 30, 30))

    def draw_effects(self):
        current_time = time.time()
        
        # Textos e ícones flutuantes
        for text in self.floating_texts: text.draw(self.screen)
        for icon in self.floating_icons: icon.draw(self.screen)
        
        # Efeitos de clique
        for effect in self.click_effects:
            elapsed = current_time - effect["start_time"]
            progress = elapsed / effect["duration"]
            if progress < 1.0:
                alpha = int(255 * (1 - progress))
                radius = int(20 * progress)
                surf = pygame.Surface((radius*2, radius*2), pygame.SRCALPHA)
                pygame.draw.circle(surf, (*WHITE, alpha), (radius, radius), radius, 2)
                self.screen.blit(surf, (effect["pos"][0]-radius, effect["pos"][1]-radius))
        
        # Presentes de pernil
        for gift in self.pernil_gifts:
            elapsed = current_time - gift["start_time"]
            progress = elapsed / gift["duration"]
            if progress < 1.0:
                alpha = int(255 * (1 - progress))
                size = int(50 * (1 + progress * 0.5))
                gift_surface = pygame.Surface((size, size), pygame.SRCALPHA)
                pygame.draw.circle(gift_surface, (*GOLD, alpha // 3), (size // 2, size // 2), size // 2)
                self.screen.blit(gift_surface, (gift["pos"][0]-size//2, gift["pos"][1]-size//2))
        
        # Notificações de eventos
        for notification in self.event_notifications:
            notification.draw(self.screen)
