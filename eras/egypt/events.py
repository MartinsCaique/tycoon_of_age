# eras/egypt/events.py

import random

class EgyptEvents:
    def __init__(self, game_state, event_system):
        self.game_state = game_state
        self.event_system = event_system

    def trigger_random_event(self):
        # Exemplo de evento aleatório
        events = [
            "Inundação do Nilo",
            "Festa de Osíris",
            "Ataque de invasores",
            "Descoberta arqueológica"
        ]
        event = random.choice(events)
        print(f"[Evento Egito] {event} disparado!")
        return event
