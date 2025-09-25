import time
import random

class ProductionSystem:
    def __init__(self, game_state):
        self.game_state = game_state
    
    def update(self, dt):
        """Atualiza a produção automática de recursos"""
        self.update_auto_collection()
        self.update_pernil_gifts()
    
    def update_auto_collection(self):
        """Atualiza a coleta automática de ossos"""
        current_time = time.time()
        dt = current_time - self.game_state.last_auto_collection
        
        if dt >= 1.0 and self.game_state.auto_bones_per_second > 0:
            # Aplica multiplicador de produção (boosts/debuffs)
            production_multiplier = self.game_state.get_current_production_multiplier()
            effective_production = self.game_state.auto_bones_per_second * production_multiplier
            
            bones_gained = int(effective_production * dt)
            if bones_gained > 0:
                self.game_state.add_bones(bones_gained)
                
                # Adiciona efeito visual se possível
                auto_pos = (random.randint(50, 310), random.randint(150, 250))
                self.add_floating_icon("bone", auto_pos, bones_gained)
                
            self.game_state.last_auto_collection = current_time
    
    def update_pernil_gifts(self):
        """Atualiza os presentes de pernil"""
        if time.time() - self.game_state.last_pernil_gift > self.game_state.pernil_gift_interval:
            gift_amount = random.randint(1, 2)
            self.game_state.pernil += gift_amount
            gift_pos = (random.randint(50, 310), random.randint(100, 200))
            
            # Adiciona à lista de presentes para efeito visual
            if not hasattr(self.game_state, 'pernil_gifts'):
                self.game_state.pernil_gifts = []
                
            self.game_state.pernil_gifts.append({
                "pos": gift_pos, 
                "amount": gift_amount, 
                "timer": 3.0, 
                "bounce": 0
            })
            
            self.add_floating_icon("pernil", gift_pos, gift_amount)
            
            self.game_state.last_pernil_gift = time.time()
            self.game_state.pernil_gift_interval = random.randint(30, 60)
    
    def add_floating_icon(self, icon_type, pos, amount=1):
        """Adiciona um ícone flutuante"""
        from utils.constants import FLOATING_ICON_SETTINGS
        
        if icon_type not in FLOATING_ICON_SETTINGS:
            return
            
        settings = FLOATING_ICON_SETTINGS[icon_type]
        
        varied_pos = [
            pos[0] + random.randint(-20, 20),
            pos[1] + random.randint(-10, 10)
        ]
        varied_speed = settings["speed"] + random.randint(-20, 20)
        
        floating_icon = {
            "type": icon_type,
            "pos": varied_pos,
            "speed": varied_speed,
            "timer": settings["duration"],
            "max_timer": settings["duration"],
            "amount": amount,
            "fade_start": settings["fade_start"]
        }
        
        if not hasattr(self.game_state, 'floating_icons'):
            self.game_state.floating_icons = []
            
        self.game_state.floating_icons.append(floating_icon)