import time
import random
import math

class RouletteSystem:
    def __init__(self, game_state):
        self.game_state = game_state
        self.spinning = False
        self.spin_start_time = 0
        self.rotation = 0
        self.result_display = None
        self.result_display_timer = 0
        
        # Configuração dos segmentos
        self.segments = {
            "bones_small": {
                "name": "Poucos Ossos",
                "color": (139, 69, 19),
                "description": "Você encontrou alguns ossos",
                "resource": "bones",
                "multiplier": 0.1
            },
            "bones_medium": {
                "name": "Muitos Ossos", 
                "color": (210, 180, 140),
                "description": "Grande descoberta de ossos!",
                "resource": "bones",
                "multiplier": 0.3
            },
            "pernil": {
                "name": "Pernil Especial",
                "color": (255, 215, 0),
                "description": "Você ganhou um pernil!",
                "resource": "pernil",
                "amount": 1
            },
            "production_boost": {
                "name": "Trabalho Eficiente",
                "color": (34, 139, 34),
                "description": "Produção aumentada em 15%!",
                "type": "production_boost",
                "boost": 0.15
            },
            "penalty": {
                "name": "Tempestade",
                "color": (220, 20, 60),
                "description": "Uma tempestade destruiu alguns recursos",
                "type": "penalty",
                "loss": 0.2
            },
            "jackpot": {
                "name": "GRANDE DESCOBERTA",
                "color": (255, 215, 0),
                "description": "Você encontrou um tesouro ancestral!",
                "resource": "bones", 
                "multiplier": 1.0
            }
        }
    
    def update(self, dt):
        """Atualiza o sistema da roleta"""
        self.update_rotation(dt)
        self.update_result_display()
    
    def get_current_era_info(self):
        """Retorna informações da era atual"""
        era_configs = {
            1: {"name": "Pré-História", "valuable_currency": "pernil", "unlock_threshold": 100},
            2: {"name": "Egito", "valuable_currency": "gold", "unlock_threshold": 100},
            3: {"name": "Roma", "valuable_currency": "denarius", "unlock_threshold": 100},
            4: {"name": "Moderno", "valuable_currency": "dollars", "unlock_threshold": 100},
            5: {"name": "Contemporâneo", "valuable_currency": "bitcoins", "unlock_threshold": 100},
            6: {"name": "Alien", "valuable_currency": "crystals", "unlock_threshold": 100}
        }
        return era_configs.get(self.game_state.current_era, era_configs[1])
    
    def is_roulette_unlocked(self):
        """Verifica se a roleta está desbloqueada na era atual"""
        era_info = self.get_current_era_info()
        valuable_currency = era_info["valuable_currency"]
        threshold = era_info["unlock_threshold"]
        
        # Para a pré-história, verifica se tem pelo menos 100 ossos (moeda base)
        if self.game_state.current_era == 1:
            return self.game_state.bones >= threshold
        
        # Para outras eras, implementar verificação da moeda valiosa quando necessário
        return self.game_state.bones >= threshold
    
    def get_roulette_cost(self):
        """Retorna o custo para girar a roleta baseado na era atual"""
        era_info = self.get_current_era_info()
        
        # Para a pré-história, custa 3 pernis
        if self.game_state.current_era == 1:
            return {"currency": "pernil", "amount": 3}
        
        # Para outras eras, implementar custos específicos quando necessário
        return {"currency": "pernil", "amount": 3}
    
    def can_spin(self):
        """Verifica se pode girar a roleta"""
        if not self.is_roulette_unlocked():
            return False
            
        cost_info = self.get_roulette_cost()
        currency = cost_info["currency"]
        amount = cost_info["amount"]
        
        # Verifica se tem recursos suficientes
        if currency == "pernil":
            return self.game_state.pernil >= amount
        elif currency == "bones":
            return self.game_state.bones >= amount
        
        return False
    
    def get_unlock_status_message(self):
        """Retorna mensagem sobre o status de desbloqueio da roleta"""
        if self.is_roulette_unlocked():
            cost_info = self.get_roulette_cost()
            return f"Roleta disponível! Custa {cost_info['amount']} {cost_info['currency']}"
        else:
            era_info = self.get_current_era_info()
            threshold = era_info["unlock_threshold"]
            current_bones = self.game_state.bones
            needed = threshold - current_bones
            return f"Roleta bloqueada. Precisas de {needed} ossos para desbloquear."
    
    def consume_spin_resources(self):
        """Consome recursos para girar"""
        if not self.can_spin():
            return False
            
        cost_info = self.get_roulette_cost()
        currency = cost_info["currency"]
        amount = cost_info["amount"]
        
        if currency == "pernil" and self.game_state.pernil >= amount:
            self.game_state.pernil -= amount
            return True
        elif currency == "bones" and self.game_state.bones >= amount:
            self.game_state.bones -= amount
            return True
            
        return False
    
    def get_segments(self):
        """Retorna os segmentos da roleta"""
        return self.segments
    
    def get_random_result(self):
        """Seleciona um resultado aleatório"""
        segment_keys = list(self.segments.keys())
        selected_key = random.choice(segment_keys)
        result = self.segments[selected_key].copy()
        result["type"] = selected_key
        
        # Calcula valores específicos
        if result.get("multiplier"):
            result["amount"] = int(self.game_state.bones * result["multiplier"])
        elif "amount" not in result and result.get("resource") == "bones":
            result["amount"] = random.randint(10, 50)
            
        return result
    
    def apply_result(self, result):
        """Aplica o resultado da roleta"""
        if result.get("resource") == "bones":
            amount = result.get("amount", 0)
            self.game_state.bones += amount
            
        elif result.get("resource") == "pernil":
            amount = result.get("amount", 1)
            self.game_state.pernil += amount
            
        elif result.get("type") == "production_boost":
            boost = result.get("boost", 0.15)
            self.game_state.auto_bones_per_second *= (1 + boost)
            
        elif result.get("type") == "penalty":
            loss = result.get("loss", 0.2)
            self.game_state.bones = int(self.game_state.bones * (1 - loss))
    
    def update_rotation(self, dt):
        """Atualiza a rotação da roleta"""
        if self.spinning:
            spin_time = time.time() - self.spin_start_time
            if spin_time < 3.0:  # Gira por 3 segundos
                speed = 720 * (1 - spin_time / 3.0) + 180
                self.rotation += speed * dt
            else:
                self.spinning = False
        else:
            self.rotation += 0.5 * dt  # Rotação lenta quando parada
    
    def update_result_display(self):
        """Atualiza exibição do resultado"""
        if self.result_display_timer > 0 and time.time() > self.result_display_timer:
            self.result_display = None
            self.result_display_timer = 0
