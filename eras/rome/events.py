import random

class RomeEvents:
    def __init__(self, game_state, event_system):
        self.game_state = game_state
        self.event_system = event_system
        
    def get_random_events(self):
        """Retorna lista de eventos aleatórios da era romana"""
        return [
            {
                "id": "gallic_victory",
                "name": "Vitória nas Gálias",
                "description": "Suas legiões conquistaram territórios gauleses! +100 denários",
                "type": "positive",
                "effect": {"denarios": 100},
                "probability": 0.12
            },
            {
                "id": "barbarian_invasion",
                "name": "Invasão Bárbara",
                "description": "Tribos bárbaras atacaram as fronteiras! -40 denários",
                "type": "negative",
                "effect": {"denarios": -40},
                "probability": 0.1
            },
            {
                "id": "jupiter_blessing",
                "name": "Bênção de Júpiter",
                "description": "O rei dos deuses favorece Roma! Produção +20% por 45 segundos",
                "type": "boost",
                "effect": {"production_boost": 0.2, "duration": 45},
                "probability": 0.08
            },
            {
                "id": "slave_revolt",
                "name": "Revolta de Escravos",
                "description": "Escravos se rebelaram como Espártaco! -25% produção por 30 segundos",
                "type": "debuff",
                "effect": {"production_debuff": 0.25, "duration": 30},
                "probability": 0.09
            },
            {
                "id": "imperial_treasure",
                "name": "Tesouro Imperial",
                "description": "Encontrou um tesouro enterrado de imperadores! +4 sestércios",
                "type": "positive",
                "effect": {"sestercios": 4},
                "probability": 0.05
            },
            {
                "id": "senate_conspiracy",
                "name": "Conspiração do Senado",
                "description": "Senadores tramam contra você como fizeram com César! -30 denários",
                "type": "negative",
                "effect": {"denarios": -30},
                "probability": 0.11
            },
            {
                "id": "gladiator_games",
                "name": "Jogos Gladiatoriais",
                "description": "Os jogos no Coliseu foram um sucesso! +75 denários",
                "type": "positive",
                "effect": {"denarios": 75},
                "probability": 0.13
            },
            {
                "id": "aqueduct_discovery",
                "name": "Descoberta Arquitetônica",
                "description": "Engenheiros descobriram nova técnica de aquedutos! +200 denários",
                "type": "rare_positive",
                "effect": {"denarios": 200},
                "probability": 0.03
            },
            {
                "id": "mars_favor",
                "name": "Favor de Marte",
                "description": "O deus da guerra abençoa suas campanhas! +2 sestércios",
                "type": "positive",
                "effect": {"sestercios": 2},
                "probability": 0.07
            },
            {
                "id": "volcanic_eruption",
                "name": "Erupção Vulcânica",
                "description": "O Vesúvio ameaça como em Pompéia! -30% produção por 40 segundos",
                "type": "debuff",
                "effect": {"production_debuff": 0.3, "duration": 40},
                "probability": 0.06
            },
            {
                "id": "merchant_caravan",
                "name": "Caravana de Mercadores",
                "description": "Mercadores da Rota da Seda chegaram! +90 denários",
                "type": "positive",
                "effect": {"denarios": 90},
                "probability": 0.1
            },
            {
                "id": "plague_outbreak",
                "name": "Surto de Peste",
                "description": "Uma peste se espalha pelas cidades! -15% produção por 35 segundos",
                "type": "debuff",
                "effect": {"production_debuff": 0.15, "duration": 35},
                "probability": 0.08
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
        if "denarios" in effect:
            denarios_to_add = effect["denarios"]
            if denarios_to_add > 0:
                self.game_state.add_resource('denarios', denarios_to_add)
            else:
                # Para valores negativos, subtrair diretamente dos denários atuais
                current_denarios = self.game_state.get_resource('denarios')
                self.game_state.add_resource('denarios', max(-current_denarios, denarios_to_add))
        
        if "sestercios" in effect:
            current_sestercios = self.game_state.get_resource('sestercios')
            change = effect["sestercios"]
            if change < 0:
                change = max(-current_sestercios, change)
            self.game_state.add_resource('sestercios', change)
        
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