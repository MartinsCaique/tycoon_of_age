import random

class EgyptEvents:
    def __init__(self, game_state, event_system):
        self.game_state = game_state
        self.event_system = event_system
        
    def get_random_events(self):
        """Retorna lista de eventos aleatórios da era do Egito"""
        return [
            {
                "id": "nile_flood",
                "name": "Cheia do Nilo",
                "description": "O Nilo transbordou fertilizando suas terras! +75 trigo",
                "type": "positive",
                "effect": {"wheat": 75},
                "probability": 0.15
            },
            {
                "id": "locust_plague",
                "name": "Praga de Gafanhotos",
                "description": "Gafanhotos devoraram suas plantações! -30 trigo",
                "type": "negative",
                "effect": {"wheat": -30},
                "probability": 0.12
            },
            {
                "id": "ra_blessing",
                "name": "Bênção de Rá",
                "description": "O deus Rá abençoou suas colheitas! Produção +15% por 40 segundos",
                "type": "boost",
                "effect": {"production_boost": 0.15, "duration": 40},
                "probability": 0.08
            },
            {
                "id": "sandstorm",
                "name": "Tempestade de Areia",
                "description": "Uma tempestade de areia danificou suas estruturas! -20% produção por 25 segundos",
                "type": "debuff",
                "effect": {"production_debuff": 0.2, "duration": 25},
                "probability": 0.1
            },
            {
                "id": "pharaoh_treasure",
                "name": "Tesouro do Faraó",
                "description": "Encontrou um tesouro enterrado! +3 ouro",
                "type": "positive",
                "effect": {"gold": 3},
                "probability": 0.05
            },
            {
                "id": "tomb_robbery",
                "name": "Saque de Tumba",
                "description": "Ladrões roubaram parte dos seus recursos! -20 trigo",
                "type": "negative",
                "effect": {"wheat": -20},
                "probability": 0.13
            },
            {
                "id": "pyramid_workers",
                "name": "Trabalhadores da Pirâmide",
                "description": "Trabalhadores especializados se ofereceram para ajudar! +45 trigo",
                "type": "positive",
                "effect": {"wheat": 45},
                "probability": 0.1
            },
            {
                "id": "ancient_papyrus",
                "name": "Papiro Ancestral",
                "description": "Descobriu segredos antigos em um papiro! +150 trigo",
                "type": "rare_positive",
                "effect": {"wheat": 150},
                "probability": 0.03
            },
            {
                "id": "isis_gift",
                "name": "Dádiva de Ísis",
                "description": "A deusa Ísis recompensou sua devoção! +1 ouro",
                "type": "positive",
                "effect": {"gold": 1},
                "probability": 0.07
            },
            {
                "id": "drought",
                "name": "Grande Seca",
                "description": "Uma seca terrível afetou toda a região! -25% produção por 35 segundos",
                "type": "debuff",
                "effect": {"production_debuff": 0.25, "duration": 35},
                "probability": 0.08
            },
            {
                "id": "caravan_trade",
                "name": "Caravana Comercial",
                "description": "Uma caravana trouxe bons negócios! +60 trigo",
                "type": "positive",
                "effect": {"wheat": 60},
                "probability": 0.12
            },
            {
                "id": "mummy_curse",
                "name": "Maldição da Múmia",
                "description": "Despertou uma múmia antiga! Produção -10% por 30 segundos",
                "type": "debuff",
                "effect": {"production_debuff": 0.1, "duration": 30},
                "probability": 0.09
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
        if "wheat" in effect:
            wheat_to_add = effect["wheat"]
            if wheat_to_add > 0:
                self.game_state.add_wheat(wheat_to_add)
            else:
                # Para valores negativos, subtrair diretamente do trigo atual
                self.game_state.wheat = max(0, self.game_state.wheat + wheat_to_add)
        
        if "gold" in effect:
            self.game_state.gold = max(0, self.game_state.gold + effect["gold"])
        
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