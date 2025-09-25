import random

class PrehistoricEvents:
    def __init__(self, game_state, event_system):
        self.game_state = game_state
        self.event_system = event_system
        
    def get_random_events(self):
        """Retorna lista de eventos aleatórios da era pré-histórica"""
        return [
            {
                "id": "mammoth_hunt",
                "name": "Caça ao Mamute",
                "description": "Sua tribo encontrou um mamute! +50 ossos",
                "type": "positive",
                "effect": {"bones": 50},
                "probability": 0.15
            },
            {
                "id": "cave_bear",
                "name": "Urso da Caverna",
                "description": "Um urso destruiu parte dos seus equipamentos! -20 ossos",
                "type": "negative", 
                "effect": {"bones": -20},
                "probability": 0.1
            },
            {
                "id": "fire_discovery",
                "name": "Descoberta do Fogo",
                "description": "Sua tribo dominou o fogo! Produção +10% por 30 segundos",
                "type": "boost",
                "effect": {"production_boost": 0.1, "duration": 30},
                "probability": 0.08
            },
            {
                "id": "storm",
                "name": "Tempestade Violenta",
                "description": "Uma tempestade danificou suas ferramentas! -15% produção por 20 segundos",
                "type": "debuff",
                "effect": {"production_debuff": 0.15, "duration": 20},
                "probability": 0.12
            },
            {
                "id": "pernil_gift",
                "name": "Caça Abundante",
                "description": "Grande caçada! +2 pernis",
                "type": "positive",
                "effect": {"pernil": 2},
                "probability": 0.05
            },
            {
                "id": "tool_break",
                "name": "Ferramenta Quebrada",
                "description": "Uma de suas ferramentas quebrou! -10 ossos",
                "type": "negative",
                "effect": {"bones": -10},
                "probability": 0.15
            },
            {
                "id": "tribe_growth",
                "name": "Crescimento da Tribo",
                "description": "Novos membros se juntaram à tribo! +30 ossos",
                "type": "positive",
                "effect": {"bones": 30},
                "probability": 0.1
            },
            {
                "id": "ancient_bones",
                "name": "Ossos Ancestrais",
                "description": "Você encontrou ossos de criaturas antigas! +100 ossos",
                "type": "rare_positive",
                "effect": {"bones": 100},
                "probability": 0.03
            }
        ]
    
    def trigger_random_event(self):
        """Dispara um evento aleatório baseado nas probabilidades"""
        events = self.get_random_events()
        
        for event in events:
            if random.random() < event["probability"]:
                self.apply_event(event)
                return event
        return None
    
    def apply_event(self, event):
        """Aplica os efeitos de um evento"""
        effect = event["effect"]
        
        # Aplicar efeitos de recursos
        if "bones" in effect:
            bones_to_add = effect["bones"]
            if bones_to_add > 0:
                self.game_state.add_bones(bones_to_add)
            else:
                # Para valores negativos, subtrair diretamente dos ossos atuais
                self.game_state.bones = max(0, self.game_state.bones + bones_to_add)
        
        if "pernil" in effect:
            self.game_state.pernil = max(0, self.game_state.pernil + effect["pernil"])
        
        # Aplicar boost de produção
        if "production_boost" in effect:
            boost = effect["production_boost"]
            duration = effect.get("duration", 30)
            self.game_state.apply_production_boost(boost, duration)
        
        # Aplicar debuff de produção
        if "production_debuff" in effect:
            debuff = effect["production_debuff"]
            duration = effect.get("duration", 20)
            self.game_state.apply_production_debuff(debuff, duration)
        
        # Publicar evento para interface
        self.event_system.publish("random_event_triggered", {
            "event": event,
            "message": event["description"]
        })
