import time
import random

class RandomEventSystem:
    def __init__(self, game_state, event_system):
        self.game_state = game_state
        self.event_system = event_system
        self.last_event_check = time.time()
        self.event_interval = random.randint(60, 180)  # 1-3 minutos
        self.current_era_events = None
        self.load_era_events()
        
    def load_era_events(self):
        """Carrega eventos da era atual"""
        try:
            if self.game_state.current_era.__class__.__name__ == "PrehistoricEra":
                from eras.prehistoric.events import PrehistoricEvents
                self.current_era_events = PrehistoricEvents(self.game_state, self.event_system)
        except ImportError:
            self.current_era_events = None
    
    def update(self, dt):
        """Atualiza o sistema de eventos aleatórios"""
        current_time = time.time()
        
        # Verifica se é hora de tentar um evento aleatório
        if current_time - self.last_event_check >= self.event_interval:
            self.try_trigger_random_event()
            self.last_event_check = current_time
            # Redefine intervalo para próximo evento
            self.event_interval = random.randint(60, 180)
    
    def try_trigger_random_event(self):
        """Tenta disparar um evento aleatório"""
        if self.current_era_events:
            event = self.current_era_events.trigger_random_event()
            if event:
                # Event foi disparado, publicar para interface
                self.event_system.publish("random_event_occurred", {
                    "event": event,
                    "message": event["description"],
                    "type": event["type"]
                })